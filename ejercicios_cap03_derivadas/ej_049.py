"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 49.
Hallar la derivada de:  y = (tg(x/2) + cotg(x/2))/x
Respuesta del libro: (expresion larga; ver libro)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = (sp.tan(x/2) + sp.cot(x/2))/x
respuesta_libro = None
resolver(y, x, respuesta_libro)
