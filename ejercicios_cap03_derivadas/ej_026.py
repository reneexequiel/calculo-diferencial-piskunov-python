"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 26.
Hallar la derivada de:  y = t^3/(1 + t^2)
Respuesta del libro: t^2(3 + t^2)/(1 + t^2)^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

t = sp.symbols('t', positive=True)
y = t**3/(1 + t**2)
respuesta_libro = t**2*(3 + t**2)/(1 + t**2)**2
resolver(y, t, respuesta_libro)
