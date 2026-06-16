"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 89.
Hallar la derivada de:  r = a^(ln theta)
Respuesta del libro: a^(ln theta) ln a / theta
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

theta = sp.symbols('theta', positive=True)
a = sp.symbols('a', positive=True)
y = a**sp.ln(theta)
respuesta_libro = a**sp.ln(theta)*sp.ln(a)/theta
resolver(y, theta, respuesta_libro)
