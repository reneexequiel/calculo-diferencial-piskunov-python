"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 115.
Hallar la derivada de:  y = x^5 (a+3x)^3 (a-2x)^2
Respuesta del libro: 5x^4 (a+3x)^2 (a-2x)(a^2+2ax-12x^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
a = sp.symbols('a')
y = x**5*(a+3*x)**3*(a-2*x)**2
respuesta_libro = 5*x**4*(a+3*x)**2*(a-2*x)*(a**2+2*a*x-12*x**2)
resolver(y, x, respuesta_libro)
