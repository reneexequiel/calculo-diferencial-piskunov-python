"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 104.
Hallar la derivada de:  y = x^(sen x)
Respuesta del libro: x^(sen x) (sen x / x + ln x cos x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = x**sp.sin(x)
respuesta_libro = x**sp.sin(x)*(sp.sin(x)/x + sp.cos(x)*sp.ln(x))
resolver(y, x, respuesta_libro)
