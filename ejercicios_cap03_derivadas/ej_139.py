"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 139.
Hallar la derivada de:  y = (1/3) ln((x+1)/sqrt(x^2-x+1)) + (1/sqrt 3) arctg((2x-1)/sqrt 3)
Respuesta del libro: 1/(x^3+1)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.ln((x+1)/sp.sqrt(x**2-x+1))/3 + sp.atan((2*x-1)/sp.sqrt(3))/sp.sqrt(3)
respuesta_libro = 1/(x**3+1)
resolver(y, x, respuesta_libro)
