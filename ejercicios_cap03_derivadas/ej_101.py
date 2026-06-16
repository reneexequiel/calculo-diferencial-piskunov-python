"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 101.
Hallar la derivada de:  y = x^(ln x)
Respuesta del libro: x^(ln x - 1) ln(x^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = x**sp.ln(x)
respuesta_libro = x**(sp.ln(x) - 1)*2*sp.ln(x)
resolver(y, x, respuesta_libro)
