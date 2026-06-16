"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 183.
Hallar y^(IV) de:  y = x^3/(1-x)
Respuesta del libro: y^(IV) = 24/(1-x)^5
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = x**3/(1-x)
respuesta_libro = sp.factorial(4)/(1-x)**5
resolver_orden(y, x, 4, respuesta_libro)
