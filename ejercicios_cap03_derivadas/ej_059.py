"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 59.
Hallar la derivada de:  f(x) = sen(ln x)
Respuesta del libro: cos(ln x)/x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.sin(sp.ln(x))
respuesta_libro = sp.cos(sp.ln(x))/x
resolver(y, x, respuesta_libro)
