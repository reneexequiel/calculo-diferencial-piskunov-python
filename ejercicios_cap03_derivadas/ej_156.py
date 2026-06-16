"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 156.
Demostrar que du/dv = tg 2s  si:  u = 2 ln cotg s,  v = tg s + cotg s
    (se trata como curva parametrica con parametro s: x=v, y=u)
Respuesta del libro: du/dv = tg 2s
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

s = sp.symbols('s')
x_t = sp.tan(s) + sp.cot(s)
y_t = 2*sp.ln(sp.cot(s))
respuesta_libro = sp.tan(2*s)
resolver_parametrica(x_t, y_t, s, respuesta_libro)
