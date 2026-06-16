"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 114.
Hallar la derivada de:  y = x(1+x^2)/sqrt(1-x^2)
Respuesta del libro: (1+3x^2-2x^4)/(1-x^2)^(3/2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = x*(1+x**2)/sp.sqrt(1-x**2)
respuesta_libro = (1+3*x**2-2*x**4)/(1-x**2)**sp.Rational(3,2)
resolver(y, x, respuesta_libro)
