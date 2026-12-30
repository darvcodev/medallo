"""Actualiza rutas de módulos y precargas con el hash de su contenido, y escribe version.js y en.html, la portada en inglés. --revisar no escribe: sale con 1 si falta."""
from hashlib import sha256
import json
from pathlib import Path
import re,sys

dist=Path(__file__).resolve().parents[1]/'dist'
p=dist/'index.html'
html=original=p.read_text()
html=re.sub(r'<script type="importmap">.*?</script>\n','',html)
# La versión también va en un módulo, para que graficos.js reconozca una página anterior.
pv=dist/'version.js'
version="// Lo escribe source/versionar_modulos.py con la versión de index.html.\nexport const VERSION='"+re.search(r'<html[^>]* data-version="(V[\d.]+)"',html)[1]+"'\n"
if '--revisar' not in sys.argv:pv.write_text(version)
elif not pv.exists() or pv.read_text()!=version:sys.exit('sin actualizar: dist/version.js')
imports={}
for f in [*sorted(dist.glob('*.js')), dist/'calle/indice.js']:
 if f.name.endswith('.min.js'):continue
 ruta='./'+f.relative_to(dist).as_posix()
 imports[ruta]=ruta+'?m='+sha256(f.read_bytes()).hexdigest()[:10]
html=re.sub(r'(<link rel="modulepreload" href=")(\./[\w.\-]+\.js)(?:\?m=[0-9a-f]+)?(">)',
            lambda m:m[1]+imports.get(m[2],m[2])+m[3],html)
insercion='<script type="importmap">'+json.dumps({'imports':imports},separators=(',',':'))+'</script>\n'
inicio=html.index('<link rel="modulepreload"')
nuevo=html[:inicio]+insercion+html[inicio:]
# La portada en inglés, /en: sólo cambia lo que leen Google y las redes. Los textos del juego los traduce idioma.js.
INGLES=[('<html lang="es"','<html lang="en"',1),
 ('<link rel="canonical" href="https://darvcodev.github.io/medallo/">','<link rel="canonical" href="https://darvcodev.github.io/medallo/en">',1),
 ('<meta property="og:url" content="https://darvcodev.github.io/medallo/">','<meta property="og:url" content="https://darvcodev.github.io/medallo/en">',1),
 ('og:locale" content="es_CO"','og:locale" content="en_US"',1),('og:locale:alternate" content="en_US"','og:locale:alternate" content="es_CO"',1),
 ('Medallo: el juego de Medellín en 3D','Medallo: a 3D open-world game set in Medellín',2),
 ('Explora Medellín en 3D a pie, en carro o en moto. Beta gratuita basada en Bogotown, desde el navegador y sin instalar nada.',
  'Explore Medellín in 3D on foot, by car or by motorcycle. A free beta based on Bogotown, in your browser with nothing to install.',3),
 ('Letrero de Medallo sobre la ciudad, con las montañas detrás','Medallo sign over the city, with the mountains behind',1),
 ('"Mundo abierto","Simulación"','"Open world","Simulation"',1),('"Navegador web"','"Web browser"',1),
 ('Cualquiera con un navegador compatible con WebGL 2','Any with a WebGL 2 browser',1)]
ingles=nuevo
for es,en,n in INGLES:
 if ingles.count(es)!=n:sys.exit(f'en.html: se esperaba {n} vez o veces en index.html: {es}')
 ingles=ingles.replace(es,en)
pe=dist/'en.html'
if '--revisar' in sys.argv:
 if nuevo!=original:sys.exit('sin actualizar: dist/index.html')
 if not pe.exists() or pe.read_text()!=ingles:sys.exit('sin actualizar: dist/en.html')
else:p.write_text(nuevo);pe.write_text(ingles)
