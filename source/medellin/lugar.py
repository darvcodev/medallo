"""Medellín dentro del mapa del juego.

El plano de Bogotown se conserva (metros, z al sur, girado 27°) y Medellín se pone en una zona vacía, a DX metros al
oriente de Bogotá. Así no se dispara ningún módulo hecho para Bogotá: todos se activan por celda o por coordenada.
"""
from pathlib import Path
import math, sys
import shapely as sh

RAIZ = Path(__file__).resolve().parents[2]
CACHE = RAIZ / 'source/medellin/cache'      # descargas; no van al repositorio
LAT, LON = 6.2088, -75.5676                 # Parque Lleras, aproximado: es sólo el origen del plano
MLAT, MLON = 110585, 110667                 # metros por grado a esta latitud
CX = 78                                     # celda del origen; DX es múltiplo de 48 m, 256 m y 768 m
DX = CX * 256
NIVEL = 1480                                # altura sobre el mar de la cota 0
NOMBRE = 'El Poblado'
MEDIO = 5                                   # celdas a cada lado del origen: 11x11, 2,8 km de lado
C, S = .889, .4579


def xy(lon, lat):
    a, b = (lon - LON) * MLON, (lat - LAT) * MLAT
    return (C * a - S * b + DX, -S * a - C * b)


def geo(x, z):
    x, d = x - DX, C * C + S * S
    return (C * x - S * z) / d / MLON + LON, (-S * x - C * z) / d / MLAT + LAT


def celda(x, z): return math.floor((x + 128) / 256), math.floor((z + 243) / 256)
def caja(i, j, pad=0): return sh.box(i*256 - 128 - pad, j*256 - 243 - pad, i*256 + 128 + pad, j*256 + 13 + pad)
def celdas(): return {(i, j) for i in range(CX - MEDIO, CX + MEDIO + 1) for j in range(-MEDIO, MEDIO + 1)}


# Dónde aparece el jugador y a dónde puede viajar: (clave, nombre, lat, lon). Coordenadas aproximadas: revisar contra OSM.
LUGARES = [
    ('lleras', 'Parque Lleras', 6.2088, -75.5676),
    ('poblado', 'Parque de El Poblado', 6.21045, -75.57097),
    ('provenza', 'Provenza', 6.2079, -75.5655),
    ('lalinde', 'Parque Lineal La Presidenta', 6.20775, -75.56982),
    ('metropoblado', 'Estación Poblado · Metro', 6.21198, -75.57812),
]
INICIOS = ('lleras', 'poblado', 'provenza')
