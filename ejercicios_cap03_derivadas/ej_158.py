"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 158.
Pendiente de la tangente a la curva  x = 2 cos t, y = sen t  en el punto
    x = 1, y = sqrt(3)/2  (es decir t = pi/3).
Respuesta del libro: -sqrt(3)/6  (= -1/(2 sqrt 3))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

t = sp.symbols('t')
x_t = 2*sp.cos(t)
y_t = sp.sin(t)
respuesta_libro = -sp.sqrt(3)/6
resolver_parametrica(x_t, y_t, t, respuesta_libro, sp.pi/3)
