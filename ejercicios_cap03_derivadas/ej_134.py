"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 134.
Hallar la derivada de:  y = arcsen(sen x)
    (resultado: +1 en cuadrantes I y IV; -1 en II y III)
Respuesta del libro: cos x/|cos x|  (+-1 segun el cuadrante)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.asin(sp.sin(x))
respuesta_libro = sp.cos(x)/sp.Abs(sp.cos(x))
resolver(y, x, respuesta_libro)
