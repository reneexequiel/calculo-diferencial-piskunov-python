"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 112.
Hallar la derivada de:  y = (x+1)^2 / ((x+2)^3 (x+3)^4)
Respuesta del libro: -(x+1)(5x^2+14x+5)/((x+2)^4 (x+3)^5)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = (x+1)**2/((x+2)**3*(x+3)**4)
respuesta_libro = -(x+1)*(5*x**2+14*x+5)/((x+2)**4*(x+3)**5)
resolver(y, x, respuesta_libro)
