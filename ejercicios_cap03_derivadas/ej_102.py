"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 102.
Hallar la derivada de:  y = e^(x^x)
Respuesta del libro: e^(x^x) (1 + ln x) x^x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.exp(x**x)
respuesta_libro = sp.exp(x**x)*(1 + sp.ln(x))*x**x
resolver(y, x, respuesta_libro)
