"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 60.
Hallar la derivada de:  f(x) = tg(ln x)
Respuesta del libro: sec^2(ln x)/x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.tan(sp.ln(x))
respuesta_libro = 1/(x*sp.cos(sp.ln(x))**2)
resolver(y, x, respuesta_libro)
