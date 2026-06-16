"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 97.
Hallar la derivada de:  y = e^x ln sen x
Respuesta del libro: e^x (cotg x + ln sen x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.exp(x)*sp.ln(sp.sin(x))
respuesta_libro = sp.exp(x)*(sp.cot(x) + sp.ln(sp.sin(x)))
resolver(y, x, respuesta_libro)
