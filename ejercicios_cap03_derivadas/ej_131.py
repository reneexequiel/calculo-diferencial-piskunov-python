"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 131.
Hallar la derivada de:  y = e^(arctg x)
Respuesta del libro: e^(arctg x)/(1+x^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.exp(sp.atan(x))
respuesta_libro = sp.exp(sp.atan(x))/(1+x**2)
resolver(y, x, respuesta_libro)
