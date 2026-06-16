"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 137.
Hallar la derivada de:  y = (1/4) ln((1+x)/(1-x)) - (1/2) arctg x
Respuesta del libro: x^2/(1-x^4)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.ln(((1+x)/(1-x))**sp.Rational(1,4)) - sp.atan(x)/2
respuesta_libro = x**2/(1-x**4)
resolver(y, x, respuesta_libro)
