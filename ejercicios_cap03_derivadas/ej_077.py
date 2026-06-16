"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 77.
Hallar la derivada de:  y = sqrt(a^2+x^2) - a ln((a + sqrt(a^2+x^2))/x)
Respuesta del libro: sqrt(a^2+x^2)/x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, a = sp.symbols('x a', positive=True)
y = sp.sqrt(a**2+x**2) - a*sp.ln((a + sp.sqrt(a**2+x**2))/x)
respuesta_libro = sp.sqrt(a**2+x**2)/x
resolver(y, x, respuesta_libro)
