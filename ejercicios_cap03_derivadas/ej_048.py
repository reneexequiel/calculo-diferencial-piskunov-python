"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 48.
Hallar la derivada de:  r = a sen^3(phi/3)
Respuesta del libro: a sen^2(phi/3) cos(phi/3)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

phi = sp.symbols('phi')
a = sp.symbols('a')
y = a*sp.sin(phi/3)**3
respuesta_libro = a*sp.sin(phi/3)**2*sp.cos(phi/3)
resolver(y, phi, respuesta_libro)
