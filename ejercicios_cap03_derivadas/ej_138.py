"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 138.
Hallar la derivada de:  y = (3x^2-1)/(3x^3) + ln sqrt(1+x^2) + arctg x
Respuesta del libro: (x^5+1)/(x^6+x^4)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = (3*x**2-1)/(3*x**3) + sp.ln(sp.sqrt(1+x**2)) + sp.atan(x)
respuesta_libro = (x**5+1)/(x**6+x**4)
resolver(y, x, respuesta_libro)
