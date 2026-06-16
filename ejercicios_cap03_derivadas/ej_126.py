"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 126.
Hallar la derivada de:  y = (1/sqrt(3)) arctg(x sqrt(3)/(1-x^2))
Respuesta del libro: (x^2+1)/(x^4+x^2+1)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.atan(x*sp.sqrt(3)/(1-x**2))/sp.sqrt(3)
respuesta_libro = (x**2+1)/(x**4+x**2+1)
resolver(y, x, respuesta_libro)
