"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 63.
Hallar la derivada de:  f(x) = (x cotg x)^2
Respuesta del libro: 2x cotg x (cotg x - x cosec^2 x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = (x*sp.cot(x))**2
respuesta_libro = 2*x*sp.cot(x)*(sp.cot(x) - x/sp.sin(x)**2)
resolver(y, x, respuesta_libro)
