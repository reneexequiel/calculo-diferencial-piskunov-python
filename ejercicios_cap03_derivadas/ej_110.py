"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 110.
Hallar la derivada (diferenciacion logaritmica) de:
    y = raiz_cubica( x(x^2+1)/(x-1)^2 )
Respuesta del libro: (1/3) y (1/x + 2x/(x^2+1) - 2/(x-1))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = (x*(x**2+1)/(x-1)**2)**sp.Rational(1,3)
respuesta_libro = (x*(x**2+1)/(x-1)**2)**sp.Rational(1,3)/3*(1/x + 2*x/(x**2+1) - 2/(x-1))
resolver(y, x, respuesta_libro)
