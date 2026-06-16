"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 157.
Pendiente de la tangente a la curva  x = cos t, y = sen t  en el punto
    x = -1/2, y = sqrt(3)/2  (es decir t = 2pi/3).
Respuesta del libro: 1/sqrt(3)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

t = sp.symbols('t')
x_t = sp.cos(t)
y_t = sp.sin(t)
respuesta_libro = 1/sp.sqrt(3)
resolver_parametrica(x_t, y_t, t, respuesta_libro, 2*sp.pi/3)
