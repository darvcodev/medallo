# Contribuir a Medallo / Contributing to Medallo

Gracias por sumarte a construir **Medallo** (Medellín en 3D en el navegador), basado en [Bogotown](https://github.com/juliannunezbarrero/bogotown) de Julián Núñez. Los cambios entran por *pull requests*.

1. Haz *fork* del repositorio y crea una rama para tu cambio.
2. Haz un solo tema por *pull request* (un edificio o parque de Medellín, una mejora del relieve, textos paisas, vehículos del Metro/Metrocable, etc.).
3. Si tocaste archivos en `dist/`, corre `python3 source/versionar_modulos.py` para actualizar el *import map*, `dist/version.js` y `dist/en.html`, y luego `node source/probar.mjs idioma` y `node source/probar.mjs menu` (lee antes [MEDELLIN.md](MEDELLIN.md): no corras `source/al_dia.mjs` con el mapa de Medellín activo).
4. En el *pull request* explica qué cambia, cómo lo probaste y en qué equipo. Si es algo visual, adjunta captura del antes y el después.

Puedes abrir *issues* y *pull requests* en español o en inglés.

Si usas un asistente de IA para hacer commits, revisa que lleven tu nombre y el correo de tu cuenta de GitHub.

## Qué cuidar

- **Rendimiento.** La ciudad se arma cuadro a cuadro mientras te mueves. No hagas trabajo pesado en un solo fotograma ni subas distancias fuera de `dist/nivelGrafico.js`.
- **Fuentes y licencias.** Todo dato, modelo, textura o sonido nuevo debe tener una licencia libre compatible y una línea en [CREDITS.md](CREDITS.md). No subas datos sin licencia abierta confirmada (por ejemplo, capas cuyo portal no especifique términos de reutilización).
- **Idioma.** El código y los comentarios van en español. Los textos de la interfaz pasan por `tr()` y llevan su traducción en `dist/ingles.js`. La ciudad y sus avisos hablan español.
- **Niños.** No pueden sufrir daño en el juego. No los ubiques donde haya carros o disparos.
- **Archivos generados.** Las celdas de Medellín (`dist/ciudad/urbana/`) y `dist/medellin.js` salen de `source/medellin/generar.py`. Cambia el generador, no el archivo resultante.

Lo que aportes al código se publica bajo la licencia [MIT](LICENSE) del proyecto.
