"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 20.
Hallar la derivada de:  y = a x^2/raiz_cubica(x) + b/(x sqrt(x)) - raiz_cubica(x)/sqrt(x)
Respuesta del libro: (5/3) a x^(2/3) - (3/2) b x^(-5/2) + (1/6) x^(-7/6)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
a, b = sp.symbols('a b')
y = a*x**2/sp.cbrt(x) + b/(x*sp.sqrt(x)) - sp.cbrt(x)/sp.sqrt(x)
respuesta_libro = sp.Rational(5,3)*a*x**sp.Rational(2,3) - sp.Rational(3,2)*b/x**sp.Rational(5,2) + sp.Rational(1,6)/x**sp.Rational(7,6)
resolver(y, x, respuesta_libro)
