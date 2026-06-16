"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 146.
Hallar dy/dx de la funcion implicita:  sqrt(x) + sqrt(y) = sqrt(a)
Respuesta del libro: dy/dx = -sqrt(y/x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y', positive=True)
a = sp.symbols('a', positive=True)
F = sp.sqrt(x) + sp.sqrt(y) - sp.sqrt(a)
respuesta_libro = -sp.sqrt(y/x)
resolver_implicita(F, x, y, respuesta_libro)
