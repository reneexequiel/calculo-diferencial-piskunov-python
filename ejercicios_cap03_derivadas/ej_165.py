"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 165.
Hallar la diferencial de:  y = x ln x/(1-x) + ln(1-x)
Respuesta del libro: dy = ln x dx /(1-x)^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = x*sp.ln(x)/(1-x) + sp.ln(1-x)
coef_libro = sp.ln(x)/(1-x)**2
resolver_diferencial(y, x, coef_libro)
