"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 133.
Hallar la derivada de:  y = x^(arcsen x)
Respuesta del libro: x^(arcsen x) (arcsen x / x + ln x / sqrt(1-x^2))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = x**sp.asin(x)
respuesta_libro = x**sp.asin(x)*(sp.asin(x)/x + sp.ln(x)/sp.sqrt(1-x**2))
resolver(y, x, respuesta_libro)
