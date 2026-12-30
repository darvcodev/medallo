# Medallo

**Medellín en 3D, directo en tu navegador.** Camina por El Poblado, sube las lomas de Provenza o maneja por la 10. Es gratis, de código abierto y no hay que instalar nada.

**Inspirado en [Bogotown](https://bogo.town) y construido sobre [su código](https://github.com/juliannunezbarrero/bogotown), de [Julián Núñez](https://x.com/JulianNunezB).** Él hizo Bogotá y abrió el motor con licencia MIT; Medallo lo lleva a Medellín. Es un proyecto independiente, no una versión oficial.

> *Medallo is Medellín, Colombia in 3D in your browser: an open-source, open-world beta built on [Bogotown](https://github.com/juliannunezbarrero/bogotown) by Julián Núñez. [English quickstart ↓](#english-quickstart)*

[![Licencia MIT](https://img.shields.io/badge/licencia-MIT-ffdb61?style=flat-square&labelColor=122022)](LICENSE)
[![Datos OpenStreetMap](https://img.shields.io/badge/mapa-OpenStreetMap%20ODbL-78ebd3?style=flat-square&labelColor=122022)](CREDITS.md)
[![Motor Three.js](https://img.shields.io/badge/3D-Three.js%20%C2%B7%20WebGL%202-008f4c?style=flat-square&labelColor=122022)](https://threejs.org)
[![Sin build](https://img.shields.io/badge/build-ninguno%20(JS%20puro)-e4ebe9?style=flat-square&labelColor=122022)](#correrlo-en-tu-computador)

![Medallo — Medellín en 3D](dist/portada-og.jpg)

---

## Estado: beta

Ya puedes caminar, manejar, hacer 9 encargos, trabajar al volante y viajar por el mapa dentro de un cuadro de 2,8 × 2,8 km. Todavía falta:

- **Alturas reales:** OpenStreetMap solo trae los pisos de 84 de los 4.237 edificios. Los demás son estimados y se ven bajos.
- **Metro y Metrocable:** aún no hay viaducto, estaciones ni trenes.
- **Juego en línea:** el código existe, pero no hay un servidor de salas publicado.
- **Rasgos de Bogotá:** tiendas, casas y algunos textos y fachadas vienen del juego original.

¿Algo se ve mal? [Abre un *issue*](https://github.com/darvcodev/medallo/issues) con el lugar y una captura.

---

## Qué trae adentro

- **El piloto de El Poblado y Provenza (2,8 × 2,8 km / 121 celdas)** generado a partir de datos abiertos de OpenStreetMap y el relieve real del Valle de Aburrá (SRTM): **4.237 edificios, 2.240 tramos viales y 14 barrios**.
- **Topografía real de ladera:** desde los ~1.493 m junto a la Avenida Regional y la Estación Poblado hasta los 1.551 m del Parque Lleras y las lomas orientales, con pendientes reales de hasta el **39 %**.
- **Tráfico vivo y vehículos:** carros, taxis, motos, bicicletas y peatones que suben y bajan las faldas de Medellín.
- **Cualquier hora del día:** luz física continua desde la madrugada hasta el atardecer dorado y la noche iluminada, con sombras dinámicas y reflejos en tiempo real.
- **Atlas interactivo de Medellín (`G`):** busca cualquier calle, carrera, barrio o cruce (por ejemplo, `10 con 43A`) y viaja en un clic.
- **Español e inglés**, controles táctiles en celular y soporte de mando (Xbox / PlayStation).

---

## Capturas en Medellín

| Vista aérea de El Poblado y el Valle de Aburrá | Parque Lleras y Carrera 37A |
| :---: | :---: |
| ![Panorámica de El Poblado](capturas/panoramica-el-poblado.jpg) | ![Parque Lleras](capturas/parque-lleras.jpg) |
| **Laderas de Provenza al atardecer (Carrera 34)** | **Conduciendo por el Parque de El Poblado (Cra. 43B con Cl. 10)** |
| ![Provenza al atardecer](capturas/provenza-atardecer.jpg) | ![Parque de El Poblado](capturas/parque-el-poblado.jpg) |
| **Noche en La Presidenta (Calle 8 con Carrera 42)** | **Portada y carga con el tren del Metro de Medellín** |
| ![El Poblado de noche](capturas/el-poblado-noche.jpg) | ![Portada de Medallo](capturas/portada-medallo.jpg) |

### Atlas interactivo (`G`)

![Mapa interactivo de Medellín](capturas/mapa-medellin.jpg)

---

## Destinos del piloto

El mapa de Medellín ya viene compilado en `dist/`. Al abrir el juego puedes viajar desde el mapa (`G`) o entrar directo con `?lugar=…`:

| Lugar | Vía de referencia | Altitud aprox. | Enlace local |
| --- | --- | :---: | --- |
| **Parque Lleras** | Carrera 37A | 1.551 m | `http://localhost:8000/?lugar=lleras` |
| **Provenza** | Carrera 34 | 1.574 m | `http://localhost:8000/?lugar=provenza` |
| **Parque de El Poblado** | Carrera 43B con Calle 10 | 1.525 m | `http://localhost:8000/?lugar=poblado` |
| **Parque Lineal La Presidenta** | Calle 8 | 1.531 m | `http://localhost:8000/?lugar=lalinde` |
| **Estación Poblado · Metro** | Avenida Regional | 1.493 m | `http://localhost:8000/?lugar=metropoblado` |

---

## Controles

| Acción | Tecla |
| --- | --- |
| Caminar o conducir | `W` `A` `S` `D` |
| Trotar / correr | `Mayús` (`Shift`) |
| Saltar o frenar | `Espacio` |
| Hablar, comprar, subir o bajar del vehículo | `E` |
| Abrir el mapa de Medellín y viajar | `G` |
| Camellar al volante (taxi / domicilios) | `K` |
| Cambiar cámara (1.ª / 3.ª persona) | `C` |
| Vista panorámica | `V` |
| Modo foto (ocultar interfaz) | `H` |
| Pito o timbre | `B` |
| Pausa, hora del día y calidad gráfica | `Esc` |

En celulares y tabletas los controles táctiles aparecen automáticamente en pantalla. Si conectas un control de Xbox o PlayStation, la interfaz cambia sola a los botones del mando.

---

## Correrlo en tu computador

**No hay paso de compilación (*zero build*).** El juego completo y las celdas del piloto de Medellín ya viven como archivos estáticos en `dist/`:

```bash
git clone --depth 1 https://github.com/darvcodev/medallo.git
cd medallo
bash jugar.sh
```

O con Python directamente:

```bash
python3 -m http.server --directory dist 8000
```

Abre **http://localhost:8000** en cualquier navegador con **WebGL 2** (Chrome, Safari, Edge o Firefox). Corre especialmente fluido en equipos con gráfica dedicada o Mac con Apple Silicon.

### Regenerar o ampliar el mapa de Medellín

Si quieres volver a descargar OpenStreetMap + el relieve SRTM y recompilar las celdas de Medellín (o cambiar el radio `MEDIO` en `source/medellin/lugar.py` para abarcar más barrios del Valle de Aburrá):

```bash
bash medellin.sh   # requiere Python 3.10+ e internet
```

Para apagar temporalmente Medellín y comparar con el mapa base de Bogotá:

```bash
.venv/bin/python source/medellin/generar.py --apagar
python3 source/versionar_modulos.py
```

---

## Cómo está organizado

| Carpeta | Contenido |
| --- | --- |
| `dist/` | El juego listo para servir: módulos ES en JavaScript puro, celdas 3D de Medellín (`dist/ciudad/urbana/`), modelos, texturas y sonidos. |
| `source/medellin/` | Generador de Medellín: proyección local (`lugar.py`), descarga Overpass + SRTM (`bajar.py`) y compilador de cuadras, relieve y atlas (`generar.py`). |
| `source/marca/` | Generador paramétrico del logo **MEDALLO** con el corte del perfil del Valle de Aburrá (`logo.py`), ícono (`icono.py`) y portada (`portada.py`). |
| `source/` | Compiladores de geometría urbana, vehículos, personas y pruebas automatizadas (`probar.mjs`). |
| `servidor/` | Salas multijugador en tiempo real (Cloudflare Workers + Durable Objects). |
| `servidor-datos/` | Servidor opcional de métricas anónimas (apagado por defecto en Medallo). |

El renderizado usa [Three.js](https://threejs.org) r178; el resto es JavaScript escrito a mano, sin frameworks ni empaquetadores. Para entender la arquitectura del piloto y los siguientes pasos técnicos, lee **[MEDELLIN.md](MEDELLIN.md)** y **[AGENTS.md](AGENTS.md)**.

---

## Hoja de ruta abierta: ¡armemos toda Medellín!

El piloto de El Poblado y Provenza ya se puede jugar, y buscamos manos paisas, colombianas y de cualquier parte para llevar **Medallo** a todo el Valle de Aburrá:

- [x] Marca **MEDALLO** con el corte topográfico del Valle de Aburrá, portada 3D propia y tren del Metro en la carga.
- [x] Generador reproducible OpenStreetMap + SRTM y piloto jugable de **El Poblado y Provenza** (121 celdas, 4.237 edificios, 2.240 vías).
- [x] Atlas interactivo de Medellín (`G`), buscador de cruces y viaje rápido entre paradas.
- [ ] **Viaducto, estaciones y trenes en marcha del Metro de Medellín** (Líneas A y B) y cabinas del **Metrocable**.
- [ ] **Alturas reales de torres** integrando fuentes abiertas con licencia verificada.
- [ ] **Hitos modelados a mano:** Parque Lleras, Provenza, Plaza Botero, Palacio de la Cultura Rafael Uribe Uribe, Laureles, Estadio Atanasio Girardot, Pueblito Paisa y Comuna 13.
- [ ] **Ampliar la cobertura** a todo Medellín, Envigado, Sabaneta, Itagüí y Bello.
- [x] Nueve encargos en El Poblado, con personajes paisas.
- [ ] **Tiendas, radio y voces en habla paisa**, más los tramos reales de la Ciclovía de Medellín.

¿Quieres sumar un barrio, modelar el Metro o mejorar las laderas? Lee **[CONTRIBUTING.md](CONTRIBUTING.md)** y **[MEDELLIN.md](MEDELLIN.md)** y manda tu *pull request*.

---

## English Quickstart

**Medallo** brings Medellín, Colombia into your browser as a free, open-source 3D open-world game — no install and no build step required:

```bash
git clone --depth 1 https://github.com/darvcodev/medallo.git
cd medallo
python3 -m http.server --directory dist 8000
```

Open **http://localhost:8000** (or `http://localhost:8000/en.html` / switch to **English** in the bottom-right corner). Walk with `W A S D`, drive cars with `E`, press `G` to open the Medellín interactive street map, and press `Esc` to change the time of day or graphics quality.

---

## Créditos y licencia

- **Código:** publicado bajo licencia **[MIT](LICENSE)**, conservando el aviso de derechos de autor de **[Bogotown](https://github.com/juliannunezbarrero/bogotown)**, creado por **Julián Núñez** y sus colaboradores, sobre cuyo extraordinario motor 3D se construye esta adaptación.
- **Mapa y relieve de Medellín:** datos viales, parques y huellas de edificios de © **[colaboradores de OpenStreetMap](https://www.openstreetmap.org/copyright)** compartidos bajo licencia **[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)**; modelo digital de elevación del Valle de Aburrá de **[Terrain Tiles / Mapzen](https://registry.opendata.aws/terrain-tiles/)** (SRTM, NASA y USGS).
- **Modelos 3D, texturas y sonidos:** conservan las licencias elegidas por sus autores, detalladas en **[CREDITS.md](CREDITS.md)** y en `dist/autos/creditos.html`.

Medallo es un proyecto independiente y sin ánimo de lucro. Los nombres comerciales o marcas que puedan aparecer en la ciudad pertenecen a sus respectivos titulares y no implican afiliación ni patrocinio; si eres titular de alguno y deseas retirarlo, abre un *issue*.
