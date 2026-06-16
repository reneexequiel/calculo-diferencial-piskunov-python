"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 46.
Hallar la derivada de:  y = sen^3(t) cos(t)
Respuesta del libro: sen^2 t (3 cos^2 t - sen^2 t)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

t = sp.symbols('t')
y = sp.sin(t)**3*sp.cos(t)
respuesta_libro = sp.sin(t)**2*(3*sp.cos(t)**2 - sp.sin(t)**2)
resolver(y, t, respuesta_libro)
