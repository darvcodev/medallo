"""Logo de Medallo, con el sistema de letras del logo de Bogotown: altas, rectas y cortadas por arriba. Aquí el corte
dibuja el valle de Aburrá: ladera alta a los lados y el río en la mitad. Letras propias, sin fuentes de terceros.
    python3 source/marca/logo.py          escribe dist/logo.svg y dist/logo-alto.svg (dos pisos, para celular)
"""
from math import cos, sin, pi
from pathlib import Path

TALLO, TRAVE, AIRE = 40, 43, 13   # grueso vertical, grueso horizontal y espacio entre letras
RE, RI = 11, 2                    # radio de las esquinas de afuera y de adentro
ANCHOS = {'M': 160, 'E': 98, 'D': 114, 'A': 122, 'L': 96, 'B': 112, 'O': 114, 'G': 114, 'T': 104, 'W': 172, 'N': 122}


def arco(cx, cy, r, a, n=5):
    return [(cx + cos(a + pi / 2 * i / n) * r, cy + sin(a + pi / 2 * i / n) * r) for i in range(n + 1)]


def caja(x0, x1, sup, inf, r):
    """Rectángulo con techo y piso inclinados: sup e inf son funciones de x. r: radio por esquina."""
    ai, ad, bd, bi = r
    p = [(x, y + sup(x)) for x, y in (arco(x0 + ai, ai, ai, pi) if ai else [(x0, 0)])]
    p += [(x, y + sup(x)) for x, y in (arco(x1 - ad, ad, ad, 1.5 * pi) if ad else [(x1, 0)])]
    p += [(x, y + inf(x)) for x, y in (arco(x1 - bd, -bd, bd, 0) if bd else [(x1, 0)])]
    p += [(x, y + inf(x)) for x, y in (arco(x0 + bi, -bi, bi, pi / 2) if bi else [(x0, 0)])]
    return p


def letra(c, x, w, techo, piso):
    s, h = TALLO, TRAVE
    baja = lambda f, d: (lambda q: f(q) + d)
    medio = lambda k, d=0: (lambda q: techo(q) + (piso(q) - techo(q)) * k + d)
    hueco = caja(x + s, x + w - s, baja(techo, h), baja(piso, -h), (RI,) * 4)
    if c == 'O':
        return [caja(x, x + w, techo, piso, (RE,) * 4), hueco]
    if c == 'D':
        return [caja(x, x + w, techo, piso, (0, 26, 26, 0)), hueco]
    if c == 'L':
        t = baja(piso, -h)
        return [[(x, techo(x)), (x + s, techo(x + s)), (x + s, t(x + s)), (x + w, t(x + w)), (x + w, piso(x + w)), (x, piso(x))]]
    if c == 'E':
        a, R, r = x + s, x + w, x + w - 10
        t, b, m1, m2 = baja(techo, h), baja(piso, -h), medio(.5, -h * .42), medio(.5, h * .42)
        return [[(x, techo(x)), (R, techo(R)), (R, t(R)), (a, t(a)), (a, m1(a)), (r, m1(r)), (r, m2(r)), (a, m2(a)), (a, b(a)), (R, b(R)), (R, piso(R)), (x, piso(x))]]
    if c == 'A':
        a, b, R = x + s, x + w - s, x + w
        m1, m2 = medio(.56), medio(.56, h * .86)
        return [[(x, piso(x))] + [(u, v + techo(u)) for u, v in arco(x + RE, RE, RE, pi)] + [(u, v + techo(u)) for u, v in arco(R - RE, RE, RE, 1.5 * pi)]
                + [(R, piso(R)), (b, piso(b)), (b, m2(b)), (a, m2(a)), (a, piso(a))],
                caja(a, b, baja(techo, h), m1, (RI,) * 4)]
    if c == 'M':
        a, b, R, k = x + s, x + w - s, x + w, x + w / 2
        return [[(x, techo(x)), (a, techo(a)), (k, medio(.40)(k)), (b, techo(b)), (R, techo(R)), (R, piso(R)), (b, piso(b)), (b, medio(.34)(b)),
                 (k, medio(.74)(k)), (a, medio(.34)(a)), (a, piso(a)), (x, piso(x))]]
    if c == 'B':
        m, d = .49, h * .40
        arriba = caja(x, x + w - 5, techo, medio(m), (0, RE, 7, 0))
        abajo = caja(x, x + w, medio(m), piso, (0, 9, RE, 0))
        return [arriba[:-1] + abajo[1:], caja(x + s, x + w - 5 - s, baja(techo, h), medio(m, -d), (RI,) * 4),
                caja(x + s, x + w - s, medio(m, d), baja(piso, -h), (RI,) * 4)]
    if c == 'G':
        f = caja(x, x + w, techo, piso, (RE,) * 4)
        n = len(f) // 4
        ai, ad, bd, bi = (f[k * n:(k + 1) * n] for k in range(4))
        n = len(hueco) // 4
        hi, hd, kd, ki = (hueco[k * n:(k + 1) * n] for k in range(4))
        corte, barra = medio(.36), medio(.49)
        R, r = x + w, x + w - s
        return [[(R, corte(R))] + ad[::-1] + ai[::-1] + bi[::-1] + bd[::-1] + [(R, barra(R)), (x + w * .5, barra(x + w * .5)), (x + w * .5, barra(x + w * .5) + h * .82), (r, barra(r) + h * .82)]
                + kd + ki + hi + hd + [(r, corte(r))]]
    if c == 'T':
        a, b = x + (w - s) / 2, x + (w + s) / 2
        t = baja(techo, h)
        return [[(x, techo(x)), (x + w, techo(x + w)), (x + w, t(x + w)), (b, t(b)), (b, piso(b)), (a, piso(a)), (a, t(a)), (x, t(x))]]
    if c == 'N':
        a, b, R = x + s, x + w - s, x + w
        return [[(x, techo(x)), (a - 2, techo(a - 2)), (b, medio(.60)(b)), (b, techo(b)), (R, techo(R)), (R, piso(R)), (b + 2, piso(b + 2)), (a, medio(.40)(a)), (a, piso(a)), (x, piso(x))]]
    if c == 'W':
        g, q = s * .98, w
        y = lambda k, u: medio(k)(u)
        X = [x, x + g, x + q * .30, x + q / 2 - g / 2, x + q / 2 + g / 2, x + q * .70, x + q - g, x + q]
        return [[(X[0], techo(X[0])), (X[1], techo(X[1])), (X[2], y(.70, X[2])), (X[3], y(.22, X[3])), (X[4], y(.22, X[4])), (X[5], y(.70, X[5])), (X[6], techo(X[6])), (X[7], techo(X[7])),
                 (x + q * .84, piso(0)), (x + q * .60, piso(0)), (x + q / 2, y(.52, x + q / 2)), (x + q * .40, piso(0)), (x + q * .16, piso(0))]]


# El perfil del valle: altura en cada borde de letra. Un solo corte recto por letra.
CRESTA = [(0, 1.0), (1, .90), (2, .78), (3, .69), (4, .70), (5, .80), (6, .91), (7, .99)]


def palabra(texto, alto, cresta, y=0, ancho=None):
    k = 1 if ancho is None else (ancho - AIRE * (len(texto) - 1)) / sum(ANCHOS[c] for c in texto)
    x, d = 0, ''
    for i, c in enumerate(texto):
        w = ANCHOS[c] * k
        a, b = cresta[i][1], cresta[i + 1][1]
        techo = lambda q, x=x, w=w, a=a, b=b: y + alto * (1 - (a + (b - a) * (q - x) / w))
        for t in letra(c, x, w, techo, lambda q: y + alto):
            d += 'M' + 'L'.join(f'{u:.1f} {v:.1f}' for u, v in t) + 'Z'
        x += w + AIRE
    return d, x - AIRE


def svg(trazos, ancho, alto, cara=('#fffdf7', '#dcd5c9'), sombra=('#5a6672', '#17222f'), fondo=20):
    mezcla = lambda t: '#' + ''.join(f'{round(int(sombra[0][k:k+2],16)*(1-t)+int(sombra[1][k:k+2],16)*t):02x}' for k in (1, 3, 5))
    capas = ''.join(f'<use href="#l" x="{i*.7:.1f}" y="{i*.5:.1f}" fill="{mezcla(i/fondo)}"/>' for i in range(fondo, 0, -1))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 {ancho+fondo*.7+4:.0f} {alto+fondo*.5+4:.0f}" role="img" aria-label="Medallo">'
            f'<defs><linearGradient id="c" x2="0" y2="1"><stop stop-color="{cara[0]}"/><stop offset="1" stop-color="{cara[1]}"/></linearGradient>'
            f'<path id="l" fill-rule="evenodd" d="{trazos}"/></defs>{capas}<use href="#l" fill="url(#c)"/></svg>')


if __name__ == '__main__':
    dist = Path(__file__).resolve().parents[2] / 'dist'
    d, w = palabra('MEDALLO', 400, CRESTA)
    (dist / 'logo.svg').write_text(svg(d, w, 400))
    a, _ = palabra('MEDA', 300, [(0, 1.), (1, .88), (2, .76), (3, .80), (4, .92)], 0, 700)
    b, _ = palabra('LLO', 215, [(i, 1) for i in range(4)], 315, 700)
    (dist / 'logo-alto.svg').write_text(svg(a + b, 700, 530))
