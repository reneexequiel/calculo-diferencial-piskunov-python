"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 98.
Hallar la derivada de:  y = x^n e^(sen x)
Respuesta del libro: x^(n-1) e^(sen x)(n + x cos x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
n = sp.symbols('n')
y = x**n*sp.exp(sp.sin(x))
respuesta_libro = x**(n-1)*sp.exp(sp.sin(x))*(n + x*sp.cos(x))
resolver(y, x, respuesta_libro)
