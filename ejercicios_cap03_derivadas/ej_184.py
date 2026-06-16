"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 184.
Hallar d^3p/dq^3 de:  p = (q^2 + a^2) arctg(q/a)
Respuesta del libro: d^3p/dq^3 = 4a^3/(a^2+q^2)^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

q = sp.symbols('q')
a = sp.symbols('a', positive=True)
y = (q**2 + a**2)*sp.atan(q/a)
respuesta_libro = 4*a**3/(a**2 + q**2)**2
resolver_orden(y, q, 3, respuesta_libro)
