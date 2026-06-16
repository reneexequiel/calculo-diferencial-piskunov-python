"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 175.
Hallar y'' de:  y = C/x^n
Respuesta del libro: y'' = n(n+1) C / x^(n+2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
C, n = sp.symbols('C n', positive=True)
y = C/x**n
respuesta_libro = n*(n+1)*C/x**(n+2)
resolver_orden(y, x, 2, respuesta_libro)
