"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 182.
Comprobar que f''(x) = 3 f(x)^5 - f(x)  para  f(x) = sqrt(sec 2x)
Respuesta del libro: f'' = 3 f^5 - f
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
f = sp.sqrt(1/sp.cos(2*x))
f2 = sp.simplify(sp.diff(f, x, 2))
rel = f2 - (3*f**5 - f)
print('f   =', f)
print("f'' =", f2)
print('Libro: f\'\' = 3 f^5 - f')
print('¿Coincide?', abs(complex(rel.subs(x, 0.3).evalf())) < 1e-9)
