"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 100.
Hallar la derivada de:  y = x^(1/x)
Respuesta del libro: x^(1/x) (1 - ln x)/x^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = x**(1/x)
respuesta_libro = x**(1/x)*(1 - sp.ln(x))/x**2
resolver(y, x, respuesta_libro)
