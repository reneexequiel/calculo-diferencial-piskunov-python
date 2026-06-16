"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 168.
Para y = sen x, en x = pi/3 con Dx = pi/18, hallar dy.
Respuesta del libro: dy = pi/36 ~ 0.0873
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
dy = sp.cos(x).subs(x, sp.pi/3)*(sp.pi/18)
print('dy =', dy, '=', float(dy))
print('Libro: dy = pi/36 ~ 0.0873 ->', abs(float(dy)-float(sp.pi/36))<1e-9)
