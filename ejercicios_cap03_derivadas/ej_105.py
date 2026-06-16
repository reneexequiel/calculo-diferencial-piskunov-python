"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 105.
Hallar la derivada de:  y = (sen x)^x
Respuesta del libro: (sen x)^x (ln sen x + x cotg x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.sin(x)**x
respuesta_libro = sp.sin(x)**x*(sp.ln(sp.sin(x)) + x*sp.cot(x))
resolver(y, x, respuesta_libro)
