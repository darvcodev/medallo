# Medallo

Medellín en 3D, en el navegador. Es una adaptación de [Bogotown](https://github.com/juliannunezbarrero/bogotown), de Julián Núñez.

## Abrirlo

```bash
bash medellin.sh     # la primera vez: baja los datos de El Poblado, arma el mapa y abre el juego
bash jugar.sh        # después: sólo abre http://localhost:8000
```

Necesita Python 3 e internet. Hasta correr `medellin.sh`, el juego abre con el mapa de Bogotá. Para volver a ese mapa: `.venv/bin/python source/medellin/generar.py --apagar && python3 source/versionar_modulos.py`.

## Estado

Ver [MEDELLIN.md](MEDELLIN.md): qué está hecho, qué falta y cómo seguir.

## Licencia

El código es [MIT](LICENSE), con el aviso de derechos de Bogotown, que hay que conservar. Mapas, modelos y sonidos tienen sus propias licencias, en [CREDITS.md](CREDITS.md). Lo derivado de OpenStreetMap se comparte bajo ODbL.
