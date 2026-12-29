"""Baja lo que necesita generar.py: calles, parques y edificios de OpenStreetMap (ODbL) y el relieve SRTM de Terrain Tiles.
    uv run --with shapely python source/medellin/bajar.py [--catastro]
--catastro baja además el número de pisos del servicio público de Catastro de Medellín. Su página no dice con qué licencia:
sirve para probar en local, pero no se debe publicar hasta tener la respuesta de la Alcaldía.
"""
import json, sys, time, urllib.parse, urllib.request
from lugar import *

AGENTE = {'user-agent': 'medallo-mapa/0.1'}
OVERPASS = ['https://overpass-api.de/api/interpreter', 'https://overpass.private.coffee/api/interpreter']
TERRENO = 'https://s3.amazonaws.com/elevation-tiles-prod/skadi/{0}/{0}W076.hgt.gz'
CATASTRO = 'https://www.medellin.gov.co/servidormapas/rest/services/mapas_nacionales/VC_Catastro/MapServer/2/query'


def pedir(url, datos=None, plazo=180):
    d = urllib.parse.urlencode(datos).encode() if datos else None
    return urllib.request.urlopen(urllib.request.Request(url, d, AGENTE), timeout=plazo).read()


def osm():
    zona = sh.union_all([caja(i, j, 40) for i, j in celdas()])
    f = '(poly:"' + ' '.join('%.6f %.6f' % geo(x, z)[::-1] for x, z in zona.exterior.coords) + '")'
    q = ''.join(f'way["{k}"]{f};' for k in 'highway landuse natural leisure waterway railway building'.split())
    q += ''.join(f'relation["type"="multipolygon"]["{k}"]{f};' for k in 'landuse natural leisure building'.split())
    q += ''.join(f'node["{k}"]{f};' for k in 'highway natural place'.split())
    q = f'[out:json][timeout:150];({q});out geom;'
    for k in range(6):
        try:
            t = pedir(OVERPASS[k % 2], {'data': q})
            n = len(json.loads(t)['elements'])
            if n < 100: sys.exit(f'OpenStreetMap devolvió sólo {n} elementos')
            (CACHE / 'osm.json').write_bytes(t)
            return print('OpenStreetMap', n, 'elementos')
        except (OSError, ValueError) as e:
            print('Reintento:', e, flush=True); time.sleep(10 * (k + 1))
    sys.exit('OpenStreetMap no responde. Intenta más tarde.')


def terreno():
    for n in ('N05', 'N06'):
        p = CACHE / f'{n}W076.hgt.gz'
        if not p.exists(): p.write_bytes(pedir(TERRENO.format(n)))
        print('Relieve', p.name, p.stat().st_size)


def catastro():
    esquinas = [geo(x, z) for i, j in celdas() for x, z in caja(i, j).exterior.coords]
    lon, lat = zip(*esquinas)
    todo, desde = [], 0
    while True:
        r = json.loads(pedir(CATASTRO, {'where': 'numero_pisos>0', 'geometry': f'{min(lon)},{min(lat)},{max(lon)},{max(lat)}', 'geometryType': 'esriGeometryEnvelope',
            'inSR': 4326, 'outSR': 4326, 'spatialRel': 'esriSpatialRelIntersects', 'outFields': 'numero_pisos', 'orderByFields': 'OBJECTID', 'resultOffset': desde,
            'resultRecordCount': 1000, 'f': 'geojson'}))
        if 'features' not in r: sys.exit(f'Catastro respondió: {str(r)[:300]}')
        todo += r['features']; desde += 1000
        print('Catastro', len(todo), flush=True)
        if len(r['features']) < 1000: break
    (CACHE / 'catastro.json').write_text(json.dumps({'type': 'FeatureCollection', 'features': todo}))


if __name__ == '__main__':
    CACHE.mkdir(exist_ok=True)
    terreno(); osm()
    if '--catastro' in sys.argv: catastro()
