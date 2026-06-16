"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 29.
Hallar la derivada de:  y = x^p/(x^m - a^m)
Respuesta del libro: x^(p-1)[(p-m)x^m - p a^m]/(x^m - a^m)^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
a, m, p = sp.symbols('a m p', positive=True)
y = x**p/(x**m - a**m)
respuesta_libro = x**(p-1)*((p - m)*x**m - p*a**m)/(x**m - a**m)**2
resolver(y, x, respuesta_libro)
