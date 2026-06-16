"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 107.
Hallar la derivada de:  y = tg((1 - e^x)/(1 + e^x))
Respuesta del libro: -2 e^x / [(1 + e^x)^2 cos^2((1-e^x)/(1+e^x))]
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.tan((1 - sp.exp(x))/(1 + sp.exp(x)))
respuesta_libro = -2*sp.exp(x)/((1 + sp.exp(x))**2*sp.cos((1 - sp.exp(x))/(1 + sp.exp(x)))**2)
resolver(y, x, respuesta_libro)
