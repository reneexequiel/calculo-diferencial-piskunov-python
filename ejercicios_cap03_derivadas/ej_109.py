"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 109.
Hallar la derivada de:  y = 10^(x tg x)
Respuesta del libro: 10^(x tg x) ln 10 (tg x + x/cos^2 x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = 10**(x*sp.tan(x))
respuesta_libro = 10**(x*sp.tan(x))*sp.ln(10)*(sp.tan(x) + x/sp.cos(x)**2)
resolver(y, x, respuesta_libro)
