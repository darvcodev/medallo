# De Bogotown a Medallo

Meta: el mismo juego, con la misma portada, menús y mecánicas, en Medellín. Primero un piloto de El Poblado y Provenza (2,8 x 2,8 km); luego el resto.

## Cómo está armado

- El plano de Bogotown no cambia. Medellín va en una zona vacía del mismo mapa, 19.968 m al oriente (`DX`). Los módulos de Bogotá se activan por celda o coordenada, así que allá no aparece ninguno y no hubo que tocarlos.
- `source/medellin/lugar.py`: origen, tamaño del piloto (`MEDIO`), lugares y puntos de inicio.
- `source/medellin/bajar.py`: OpenStreetMap (Overpass) y relieve (Terrain Tiles, SRTM de unos 30 m).
- `source/medellin/generar.py`: arma celdas, relieve, horizonte y atlas en `dist/ciudad/urbana/`, y escribe `dist/medellin.js`, que enciende el mapa.
- Leen `dist/medellin.js`: `urbana.js`, `relieve.js`, `topografia.js`, `sombraCerros.js`, `aparicion.js`, `mapa.js` y `juego.js`.
- Después de cambiar algo en `dist/`: `python3 source/versionar_modulos.py`.
- **No correr `source/al_dia.mjs` con el piloto encendido**: recalcula siluetas, copas y suelo lejano sobre todas las celdas de `urbana/`. No se ha probado con Medellín.

## Comprobado

- La base abre sin errores con la marca Medallo.
- El generador y el juego funcionan de punta a punta con un barrio inventado en una ladera: calles con pendiente, edificios, carros, peatones, minimapa y viaje.
- Con datos reales (29 de diciembre de 2026): 121 celdas, 4.237 edificios, 2.240 vías y 14 barrios. Se abrieron los cinco lugares y dos lomas, sin errores del juego. Las cotas van bien (Lleras 1.551 m, Metro 1.493 m); la pendiente mediana es 5 % y la máxima 39 %.
- Hace falta Python 3.10 o más (Shapely 2.1); `medellin.sh` lo busca solo.
- **Sin probar:** `--catastro` contra el servicio real.

## Se ve mal

- Edificios demasiado bajos: OSM sólo trae los pisos de 84 de 4.237. El resto se supone de 2 a 6, y El Poblado es de torres. Es lo que más lo aleja de la realidad.
- Las quebradas salen como una cinta de agua sobre el pasto, sin cañada ni árboles (visto desde la Transversal Superior).
- Lotes de ladera pelados: pasto liso donde hay bosque y jardines.
- No hay viaducto ni estación del Metro: en el punto de la estación sólo está la Avenida Regional.
- ~~En pantallas angostas el letrero MEDALLO de la portada se corta a la izquierda~~: corregido en `dist/index.html`.

## Pruebas

Pasan las de idioma, menú, aparición, sombra de cerros, atlas y horizonte. No se corrió la tanda completa. Con el piloto encendido fallan `urbana`, `sombraCerros`, `atlas_urbano` y `horizonte`: comprueban datos de Bogotá; apagado, pasan. La de horizonte avisa además que 29 torres de Medellín no están en la silueta lejana.

## Falta, en orden

1. ~~Correr `bash medellin.sh` y revisar `LUGARES`~~: hecho. Seguir recorriendo y anotando en "Se ve mal".
2. Pisos: donde OSM no los trae, se suponen por el área. Comparar con `--catastro`. La página de esa capa no dice la licencia: no publicar esos datos sin confirmarla con la Alcaldía.
3. Lomas: revisar pendientes y calles. SRTM mide sobre techos y copas, y puede inventar escalones entre torres. Las cotas de más de unos 100 m sobre `NIVEL` se pintan como monte de lejos (`selva` en `cerros.js`): hay que subir ese umbral, porque en Medellín allá hay barrios.
4. Casas, armería, tiendas y hospitales: siguen ubicados en Bogotá. Moverlos (`casas.js`, `armeria.js`, `vendedores.js`, `urgencias.js`). Los encargos ya están en `misionesMedellin.js`; el taxi y los domicilios funcionan solos.
5. Textos: buscar `Bogot`, `TransMilenio`, `Monserrate` y voces de la calle; pasar al habla paisa. Ciclovía: averiguar los horarios de Medellín.
6. ~~Portada: captura real del piloto de Medellín (`dist/portada.webp`, `dist/portada-og.jpg`) y tren del Metro de Medellín en la barra de carga~~: hecho.
7. Lugares hechos a mano: Parque Lleras, Provenza y Parque de El Poblado. Después el Metro en 3D, el Metrocable (partir de `cableBolivar.js`), el Centro, la Plaza Botero, Laureles y el Estadio.
8. Quitar lo de Bogotá cuando ya nada lo use, para aligerar la descarga.
9. Salas: desplegar `servidor/` y poner `PUBLICADO=true` en `multijugador.js`; mientras tanto el botón sólo sale con `?sala=nombre`. La dirección pública está en `index.html`, `datos.html`, `sitemap.xml`, `robots.txt` y `source/versionar_modulos.py`: cambiarla ahí si hay dominio propio.
10. Publicar: con los cambios en `main`, `bash source/publicar.sh` sube `dist/` a la rama `gh-pages`, que sirve GitHub Pages.
11. Video: `node source/marca/video.mjs CARPETA` graba las tomas y las une.

## Reglas

- Nada se conecta a `bogo.town`. En local el multijugador busca `ws://localhost:8787` (`cd servidor && npx wrangler dev`). La medición está apagada (`SITIO` en `dist/uso.js`).
- Conservar `LICENSE` y el crédito a Julián Núñez.
- Las demás reglas del código están en [AGENTS.md](AGENTS.md). Allí, "bogo.town" y "main se publica solo" describen el proyecto original.
