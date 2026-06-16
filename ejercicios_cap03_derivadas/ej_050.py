"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 50.
Hallar la derivada de:  y = a (1 - cos^2(x/2))^2
Respuesta del libro: 2a sen^3(x/2) cos(x/2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a')
y = a*(1 - sp.cos(x/2)**2)**2
respuesta_libro = 2*a*sp.sin(x/2)**3*sp.cos(x/2)
resolver(y, x, respuesta_libro)
