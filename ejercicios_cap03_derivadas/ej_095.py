"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 95.
Hallar la derivada de:  y = a^(tg nx)
Respuesta del libro: n a^(tg nx) sec^2(nx) ln a
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a', positive=True)
n = sp.symbols('n')
y = a**sp.tan(n*x)
respuesta_libro = n*a**sp.tan(n*x)*sp.ln(a)/sp.cos(n*x)**2
resolver(y, x, respuesta_libro)
