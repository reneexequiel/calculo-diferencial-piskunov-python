"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 79.
Hallar la derivada de:  y = -cos x/(2 sen^2 x) + (1/2) ln tg(x/2)
Respuesta del libro: 1/sen^3 x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = -sp.cos(x)/(2*sp.sin(x)**2) + sp.ln(sp.tan(x/2))/2
respuesta_libro = 1/sp.sin(x)**3
resolver(y, x, respuesta_libro)
