"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 106.
Hallar la derivada de:  y = (sen x)^(tg x)
Respuesta del libro: (sen x)^(tg x) (1 + sec^2 x ln sen x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.sin(x)**sp.tan(x)
respuesta_libro = sp.sin(x)**sp.tan(x)*(1 + sp.ln(sp.sin(x))/sp.cos(x)**2)
resolver(y, x, respuesta_libro)
