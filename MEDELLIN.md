# De Bogotown a Medallo

Meta: el mismo juego, con la misma portada, menús y mecánicas, en Medellín. Primero un piloto de El Poblado y Provenza (2,3 x 2,3 km); luego el resto.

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
- **Sin probar: las descargas reales y el aspecto de El Poblado de verdad.** Los servicios de mapas no se podían alcanzar desde donde se preparó esto. `--catastro` tampoco se ha corrido contra el servicio real.

## Pruebas

Pasan las de idioma, menú, aparición, sombra de cerros, atlas y horizonte. No se corrió la tanda completa. Algunas (por ejemplo `prueba_urbana.mjs`) copian `relieve.js` o `urbana.js` a una carpeta temporal y fallan porque no copian `medellin.js`: hay que agregarlo a su lista.

## Falta, en orden

1. Correr `bash medellin.sh`, recorrer el piloto y anotar lo que se vea mal. Revisar en OSM las coordenadas de `LUGARES`: son aproximadas.
2. Pisos: donde OSM no los trae, se suponen por el área. Comparar con `--catastro`. La página de esa capa no dice la licencia: no publicar esos datos sin confirmarla con la Alcaldía.
3. Lomas: revisar pendientes y calles. SRTM mide sobre techos y copas, y puede inventar escalones entre torres. Las cotas de más de unos 100 m sobre `NIVEL` se pintan como monte de lejos (`selva` en `cerros.js`): hay que subir ese umbral, porque en Medellín allá hay barrios.
4. Misiones, encargos, casas, armería, taxis y tiendas: siguen ubicados en Bogotá. Moverlos (`misiones.js`, `personajes.js`, `casas.js`, `armeria.js`, `vendedores.js`).
5. Textos: buscar `Bogot`, `TransMilenio`, `Monserrate` y voces de la calle; pasar al habla paisa. Ciclovía: averiguar los horarios de Medellín.
6. Portada: el letrero ya dice MEDALLO, pero la foto es del centro de Bogotá y el bus es un TransMilenio. Hacer una captura del piloto (`source/marca/portada.py`) y dibujar el Metro. También `portada-og.jpg`.
7. Lugares hechos a mano: Parque Lleras, Provenza y Parque de El Poblado. Después el Metro, el Metrocable (partir de `cableBolivar.js`), el Centro, la Plaza Botero, Laureles y el Estadio.
8. Quitar lo de Bogotá cuando ya nada lo use, para aligerar la descarga.
9. Antes de publicar: dominio propio (hoy hay `medallo.example` de relleno), `CREDITS.md` y `datos.html` con las fuentes de Medellín, y el servidor de salas (`servidor/`).

## Reglas

- Nada se conecta a `bogo.town`. En local el multijugador busca `ws://localhost:8787` (`cd servidor && npx wrangler dev`). La medición está apagada (`SITIO` en `dist/uso.js`).
- Conservar `LICENSE` y el crédito a Julián Núñez.
- Las demás reglas del código están en [AGENTS.md](AGENTS.md). Allí, "bogo.town" y "main se publica solo" describen el proyecto original.
