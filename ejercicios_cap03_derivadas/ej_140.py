"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 140.
Hallar la derivada de:  y = ln((1+x sqrt2+x^2)/(1-x sqrt2+x^2)) + 2 arctg(x sqrt2/(1-x^2))
Respuesta del libro: 4 sqrt2/(1+x^4)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.ln((1+x*sp.sqrt(2)+x**2)/(1-x*sp.sqrt(2)+x**2)) + 2*sp.atan(x*sp.sqrt(2)/(1-x**2))
respuesta_libro = 4*sp.sqrt(2)/(1+x**4)
resolver(y, x, respuesta_libro)
