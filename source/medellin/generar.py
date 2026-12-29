"""Arma las celdas de Medellín con lo que dejó bajar.py y las activa en el juego.
    uv run --with shapely,numpy,scipy python source/medellin/generar.py
    ... generar.py --apagar      vuelve al mapa de Bogotá, para comparar
Usa el compilador de cuadras de Bogotown (source/urbana/sectores.py) sin cambiarlo.
"""
import gzip, importlib.util, json, pickle, re, sys, types
from collections import Counter, defaultdict
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from lugar import *

DIST = RAIZ / 'dist'
DEST = DIST / 'ciudad/urbana'
CLAVES = 'highway name lanes oneway junction access landuse natural leisure service footway waterway amenity aeroway place bridge tunnel railway'.split()
nombre = lambda i, j: f'{i}_{j}'
compactar = lambda d: gzip.compress(json.dumps(d, ensure_ascii=False, separators=(',', ':')).encode(), 6, mtime=0)


def anillos(e):
    """Vía o relación de Overpass como lista de (contorno, huecos) en metros."""
    if e['type'] == 'way':
        return [([xy(p['lon'], p['lat']) for p in e.get('geometry', []) if p], [])]
    lineas = defaultdict(list)
    for m in e.get('members', []):
        g = [xy(p['lon'], p['lat']) for p in m.get('geometry') or [] if p]
        if len(g) > 1: lineas['inner' if m.get('role') == 'inner' else 'outer'].append(sh.LineString(g))
    area = lambda k: sh.union_all(list(sh.polygonize([sh.union_all(lineas[k])]).geoms)) if lineas[k] else sh.Polygon()
    g = area('outer').difference(area('inner'))
    return [(list(p.exterior.coords), [list(h.coords) for h in p.interiors]) for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and not p.is_empty]


def pisos(t, area):
    for k, div in (('building:levels', 1), ('height', 3)):
        n = re.match(r'\s*(\d+(?:[.,]\d+)?)', t.get(k, ''))
        if n and float(n[1].replace(',', '.')) / div >= .6: return min(65, max(1, round(float(n[1].replace(',', '.')) / div))), True
    # Sin dato: casa si es pequeño, bodega o comercio si es enorme. Es un supuesto, no una medida.
    return (2 if area < 220 else 4 if area < 500 else 6 if area < 1400 else 2), False


def repartir():
    red, predios, cuenta = defaultdict(list), defaultdict(list), Counter()
    todas = celdas()
    casas = []
    for e in json.loads((CACHE / 'osm.json').read_text())['elements']:
        t = e.get('tags', {})
        if e['type'] == 'node':
            if t.get('highway') in ('bus_stop', 'traffic_signals') or t.get('natural') == 'tree' or t.get('place') in ('suburb', 'neighbourhood', 'quarter'):
                p = xy(e['lon'], e['lat'])
                if celda(*p) in todas: red[celda(*p)].append(({k: v for k, v in t.items() if k in CLAVES}, [p]))
            continue
        for r, huecos in anillos(e):
            if len(r) < 2: continue
            if t.get('building') not in (None, 'no'):
                if len(r) > 3: casas.append((t, sh.make_valid(sh.Polygon(r, huecos))))
                continue
            etiquetas = {k: v for k, v in t.items() if k in CLAVES}
            if not etiquetas: continue
            etiquetas['@id'] = e['type'][0] + str(e['id'])
            g = sh.Polygon(r) if r[0] == r[-1] and len(r) > 3 else sh.LineString(r)
            for k in todas:
                if g.intersects(caja(*k, 15)): red[k].append((etiquetas, r, *huecos))
    fuente = CACHE / 'catastro.json'
    if fuente.exists():
        casas = [({'building:levels': str(f['properties']['numero_pisos'])}, sh.make_valid(sh.transform(sh.geometry.shape(f['geometry']), xy, interleaved=False)))
                 for f in json.loads(fuente.read_text())['features'] if f.get('geometry')]
    for t, g in casas:
        for p in getattr(g, 'geoms', [g]):
            if p.geom_type != 'Polygon' or p.area < 19: continue
            p = sh.Polygon(p.exterior)
            k = celda(p.centroid.x, p.centroid.y)
            if k not in todas: continue
            h, sabido = pisos(t, p.area)
            cuenta['con pisos' if sabido else 'pisos supuestos'] += 1
            predios[k].append((h, sh.to_wkb(p.simplify(.4))))
    print('Edificios', dict(cuenta), '· Catastro' if fuente.exists() else '· OpenStreetMap')
    for carpeta, datos in (('red', red), ('predios', predios)):
        (CACHE / carpeta).mkdir(exist_ok=True)
        for f in (CACHE / carpeta).glob('*.pkl'): f.unlink()
        for k, v in datos.items(): (CACHE / carpeta / (nombre(*k) + '.pkl')).write_bytes(pickle.dumps(v))


def compilador():
    """sectores.py con este plano en lugar del de Bogotá."""
    base = types.ModuleType('base')
    base.__dict__.update({k: v for k, v in globals().items() if not k.startswith('__')})
    base.__dict__.update(math=math, sys=sys, Path=Path, np=np, sh=sh, json=json, gzip=gzip, root=RAIZ, cache=CACHE, dist=DIST, xy=xy, celda=celda, caja=caja,
        nombre=nombre, compactar=lambda d, level=6: compactar(d), leer=lambda p: json.loads(gzip.decompress(p.read_bytes())), nuevas=celdas, urbanas=celdas)
    sys.modules['base'] = base
    spec = importlib.util.spec_from_file_location('sectores', RAIZ / 'source/urbana/sectores.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    # Los identificadores de los predios no pueden repetir los de Bogotá: algunos tienen fachada propia.
    m.ids = {k: 200000 + n for n, k in enumerate(sorted(celdas()))}
    return m


def codificar(a):
    a = np.rint(a).astype('<i4')
    a[1:] -= a[:-1].copy(); a[:, 1:] -= a[:, :-1].copy()
    assert a.max() < 32767 and a.min() > -32768
    return gzip.compress(a.astype('<i2').tobytes(), 7, mtime=0)


def relieve():
    lee = lambda n: np.frombuffer(gzip.decompress((CACHE / f'{n}W076.hgt.gz').read_bytes()), '>i2').reshape(3601, 3601)
    m = np.vstack([lee('N06'), lee('N05')[1:]]).astype('f4')
    m[m < -500] = NIVEL
    m = gaussian_filter(m, .97)
    def cota(x, z):
        lon, lat = geo(x, z)
        return map_coordinates(m, [(7 - lat) * 3600, (76 + lon) * 3600], order=1, mode='nearest') - NIVEL
    paginas = {(round(i / 3), round(j / 3)) for i, j in celdas()}
    paginas = {(i + u, j + v) for i, j in paginas for u in (-1, 0, 1) for v in (-1, 0, 1)}
    for i, j in paginas:
        z, x = np.mgrid[:103, :103] - 51
        (DEST / 'mdt' / (nombre(i, j) + '.bin')).write_bytes(codificar(40 * cota(i*768 + x*8, j*768 + z*8 - 115)))
    z, x = np.mgrid[-432:624, -400:301]
    h = cota(x*48 + DX, z*48)
    (DEST / 'horizonteMedellin.bin').write_bytes(codificar(2 * h))
    print('Relieve', len(paginas), 'páginas · cotas', round(float(h.min()) + NIVEL), 'a', round(float(h.max()) + NIVEL), 'm')
    return paginas


def filas(c):
    r = {}
    for i, j in sorted(c):
        a = r.setdefault(i, [])
        if a and a[-1] + 1 == j: a[-1] = j
        else: a.extend([j, j])
    return r


def atlas(anclas):
    V, G, rutas = [], [], []
    for k in sorted(celdas()):
        v, _, zonas, *_ = json.loads(gzip.decompress((DEST / (nombre(*k) + '.bin')).read_bytes()))
        for cm, cl, n, r, _ in v:
            l = sh.LineString(np.array(r) / 10)
            if l.length < .8: continue
            V.append([cl, n, [[round(x), round(z)] for x, z in l.simplify(.75).coords]])
            if l.length > 9 and n not in ('Conector', 'Vía de servicio'): rutas.append((l, n))
        for t, r, *_ in zonas:
            if t > 5 or len(r) < 3: continue
            p = sh.Polygon(np.array(r) / 10)
            if p.area > 430: G.append([t, [[round(x), round(z)] for x, z in p.simplify(1.8).exterior.coords][:-1]])
    def destino(x, z, radio):
        p = sh.Point(x, z)
        cerca = sorted((l.distance(p) + 12 * (n == 'Vía local'), i) for i, (l, n) in enumerate(rutas))
        if not cerca or cerca[0][0] > radio: return None
        l, n = rutas[cerca[0][1]]
        d = max(4, min(l.length - 4, l.project(p)))
        q, a, b = l.interpolate(d), l.interpolate(d - 2), l.interpolate(d + 2)
        return [n, round(q.x, 1), round(q.y, 1), round(math.atan2(b.x - a.x, a.y - b.y), 3), .105]
    paradas = []
    for clave, n, lat, lon in LUGARES:
        x, z = xy(lon, lat)
        d = destino(x, z, 400) if celda(x, z) in celdas() else None
        if d: paradas.append([clave, n, *d])
        else: print('Fuera del piloto o sin vía cerca:', n)
    barrios = [[n, *d] for n, x, z in anclas if (d := destino(x, z, 175))]
    (DEST / 'atlasMedellin.bin').write_bytes(compactar([V, G, barrios]))
    print('Atlas', len(V), 'vías ·', len(G), 'zonas ·', len(barrios), 'barrios')
    return paradas


def activar(paginas, paradas):
    """Lo que lee el juego (dist/medellin.js)."""
    si = paradas is not None
    if si and not paradas: sys.exit('Ningún lugar quedó sobre una vía: revisar LUGARES en lugar.py')
    inicios = [p for p in paradas or [] if p[0] in INICIOS] or paradas or []
    zonas = [{'clave': c, 'nombre': n, 'contorno': [[round(x + a, 1), round(z + b, 1)] for a, b in ((-25, -25), (25, -25), (25, 25), (-25, 25))]} for c, n, _, x, z, *_ in inicios]
    j = lambda d: json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    (DIST / 'medellin.js').write_text(f'''// Generado por source/medellin/generar.py. No editar a mano.
// Con ACTIVO en false el juego abre el mapa de Bogotá, tal como viene de Bogotown.
export const ACTIVO={j(si)}
export const DX={DX if si else 0},NIVEL={NIVEL if si else 2550},LUGAR={j('Medellín  /  ' + NOMBRE if si else '')}
export const celdasMedellin={j(filas(celdas()) if si else {})}
export const paginasMedellin={j(filas(paginas) if si else {})}
export const paradasMedellin={j(paradas or [])}
export const zonasMedellin={j(zonas)}
''')


if __name__ == '__main__':
    if '--apagar' in sys.argv:
        activar(None, None); print('Mapa de Bogotá')
    else:
        repartir()
        m, total, anclas = compilador(), np.zeros(6, int), []
        for k in sorted(celdas()):
            c, a = m.sector(k); total += c; anclas += a
        print('Celdas', len(celdas()), dict(zip(['vías', 'edificios', 'zonas', 'árboles', 'bordes', 'nodos'], total.tolist())))
        activar(relieve(), atlas(anclas))
        print('Listo. Falta: python3 source/versionar_modulos.py')
