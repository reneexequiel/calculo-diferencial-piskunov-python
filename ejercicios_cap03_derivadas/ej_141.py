"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 141.
Hallar la derivada de:  y = arccos((x^(2n)-1)/(x^(2n)+1))
Respuesta del libro: -2n|x|^n/(x(x^(2n)+1))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
n = sp.symbols('n', positive=True)
y = sp.acos((x**(2*n)-1)/(x**(2*n)+1))
respuesta_libro = -2*n*x**n/(x*(x**(2*n)+1))
resolver(y, x, respuesta_libro)
