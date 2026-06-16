"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 179.
Hallar f^(IV) de:  f(x) = ln(x+1)
Respuesta del libro: f^(IV) = -6/(x+1)^4
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.ln(x+1)
respuesta_libro = -6/(x+1)**4
resolver_orden(y, x, 4, respuesta_libro)
