"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 45.
Hallar la derivada de:  y = t sen(t) + cos(t)
Respuesta del libro: t cos t
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

t = sp.symbols('t')
y = t*sp.sin(t) + sp.cos(t)
respuesta_libro = t*sp.cos(t)
resolver(y, t, respuesta_libro)
