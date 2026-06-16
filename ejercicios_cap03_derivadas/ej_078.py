"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 78.
Hallar la derivada de:  y = ln(x + sqrt(x^2+a^2)) - sqrt(x^2+a^2)/x
Respuesta del libro: sqrt(x^2+a^2)/x^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, a = sp.symbols('x a', positive=True)
y = sp.ln(x + sp.sqrt(x**2+a**2)) - sp.sqrt(x**2+a**2)/x
respuesta_libro = sp.sqrt(x**2+a**2)/x**2
resolver(y, x, respuesta_libro)
