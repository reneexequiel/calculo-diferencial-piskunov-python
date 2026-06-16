"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 136.
Hallar la derivada de:  y = arctg(a/x) + ln sqrt((x-a)/(x+a))
Respuesta del libro: 2a^3/(x^4-a^4)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, a = sp.symbols('x a', positive=True)
y = sp.atan(a/x) + sp.ln(sp.sqrt((x-a)/(x+a)))
respuesta_libro = 2*a**3/(x**4-a**4)
resolver(y, x, respuesta_libro)
