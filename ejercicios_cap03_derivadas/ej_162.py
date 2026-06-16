"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 162.
Hallar la diferencial de:  y = (a^2 - x^2)^5
Respuesta del libro: dy = -10x(a^2-x^2)^4 dx
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a')
y = (a**2 - x**2)**5
coef_libro = -10*x*(a**2 - x**2)**4
resolver_diferencial(y, x, coef_libro)
