"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 176.
Hallar y'' de:  y = sqrt(a^2 - x^2)
Respuesta del libro: y'' = -a^2/(a^2-x^2)^(3/2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a', positive=True)
y = sp.sqrt(a**2 - x**2)
respuesta_libro = -a**2/(a**2 - x**2)**sp.Rational(3,2)
resolver_orden(y, x, 2, respuesta_libro)
