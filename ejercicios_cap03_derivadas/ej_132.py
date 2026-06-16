"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 132.
Hallar la derivada de:  y = arctg((e^x - e^(-x))/2)
Respuesta del libro: 2/(e^x + e^(-x))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.atan((sp.exp(x)-sp.exp(-x))/2)
respuesta_libro = 2/(sp.exp(x)+sp.exp(-x))
resolver(y, x, respuesta_libro)
