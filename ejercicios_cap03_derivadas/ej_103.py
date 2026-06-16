"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 103.
Hallar la derivada de:  y = (x/n)^(nx)
Respuesta del libro: n (x/n)^(nx) (1 + ln(x/n))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, n = sp.symbols('x n', positive=True)
y = (x/n)**(n*x)
respuesta_libro = n*(x/n)**(n*x)*(1 + sp.ln(x/n))
resolver(y, x, respuesta_libro)
