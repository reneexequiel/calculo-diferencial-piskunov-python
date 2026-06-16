"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 84.
Hallar la derivada de:  y = a^(x^2)
Respuesta del libro: 2x a^(x^2) ln a
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a', positive=True)
y = a**(x**2)
respuesta_libro = 2*x*a**(x**2)*sp.ln(a)
resolver(y, x, respuesta_libro)
