"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 62.
Hallar la derivada de:  r = (1/3) tg^3(phi) - tg(phi) + phi
Respuesta del libro: tg^4 phi
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

phi = sp.symbols('phi')
y = sp.tan(phi)**3/3 - sp.tan(phi) + phi
respuesta_libro = sp.tan(phi)**4
resolver(y, phi, respuesta_libro)
