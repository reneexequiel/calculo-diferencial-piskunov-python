"""
Generador de los archivos ej_NNN.py del capítulo III.
Cada registro contiene el enunciado, la función `y` y la respuesta del libro.
Ejecutar:  python _generar.py
"""
import os

AQUI = os.path.dirname(os.path.abspath(__file__))

CABECERA = '''"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio {n}.
{enun}
{resp_libro_doc}
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

{body}
'''


def dif(syms, y, coef):
    return ("{s}\ny = {y}\ncoef_libro = {c}\n"
            "resolver_diferencial(y, x, coef_libro)").format(s=syms, y=y, c=coef)


def orden(syms, y, k, libro):
    return ("{s}\ny = {y}\nrespuesta_libro = {l}\n"
            "resolver_orden(y, x, {k}, respuesta_libro)").format(s=syms, y=y, k=k, l=libro)


def ordenn(syms, y, formula):
    return ("{s}\nn = sp.symbols('n', positive=True, integer=True)\ny = {y}\n"
            "formula_libro = {f}\nresolver_orden_n(y, x, n, formula_libro)").format(
                s=syms, y=y, f=formula)


def imp2(syms, F, libro):
    return ("{s}\nF = {F}\nrespuesta_libro = {l}\n"
            "resolver_implicita2(F, x, y, respuesta_libro)").format(s=syms, F=F, l=libro)


def par(syms, x_t, y_t, libro, t0=None):
    """Cuerpo para un ejercicio de derivación paramétrica."""
    return ("{syms}\n"
            "x_t = {x}\n"
            "y_t = {y}\n"
            "respuesta_libro = {libro}\n"
            "resolver_parametrica(x_t, y_t, t, respuesta_libro, {t0})").format(
                syms=syms, x=x_t, y=y_t, libro=libro, t0=t0)


def imp(syms, F, libro):
    """Cuerpo para un ejercicio de derivación implícita F(x, y) = 0."""
    return ("{syms}\n"
            "F = {F}\n"
            "respuesta_libro = {libro}\n"
            "resolver_implicita(F, x, y, respuesta_libro)").format(
                syms=syms, F=F, libro=libro)

# Plantilla estándar: define símbolos, y, respuesta_libro y resuelve.
def std(syms, y, libro, var="x"):
    return ("{syms}\n"
            "y = {y}\n"
            "respuesta_libro = {libro}\n"
            "resolver(y, {var}, respuesta_libro)").format(
                syms=syms, y=y, libro=libro, var=var)

X = "x = sp.symbols('x', positive=True)"

# (n, enunciado, body, texto_respuesta_para_docstring)
R = []
def add(n, enun, body, resp):
    R.append((n, enun, body, resp))

# --- Ejercicios 1-6: hallar la derivada (definición) ---
add(1, "Hallar la derivada de:\n    y = x^3",
    std(X, "x**3", "3*x**2"), "Respuesta del libro: 3x^2")
add(2, "Hallar la derivada de:\n    y = 1/x",
    std(X, "1/x", "-1/x**2"), "Respuesta del libro: -1/x^2")
add(3, "Hallar la derivada de:\n    y = sqrt(x)",
    std(X, "sp.sqrt(x)", "1/(2*sp.sqrt(x))"), "Respuesta del libro: 1/(2 sqrt(x))")
add(4, "Hallar la derivada de:\n    y = 1/sqrt(x)",
    std(X, "1/sp.sqrt(x)", "-1/(2*sp.sqrt(x**3))"), "Respuesta del libro: -1/(2 sqrt(x^3))")
add(5, "Hallar la derivada de:\n    y = sen^2(x)",
    std(X, "sp.sin(x)**2", "2*sp.sin(x)*sp.cos(x)"), "Respuesta del libro: 2 sen x cos x")
add(6, "Hallar la derivada de:\n    y = 2x^2 - x",
    std(X, "2*x**2 - x", "4*x - 1"), "Respuesta del libro: 4x - 1")

# --- Ejercicios 7-9: pendiente de la tangente en un punto (cuerpo a medida) ---
add(7, "Determinar la pendiente y' de la tangente a y = x^3:\n"
       "    a) en x = 1   (libro: 3)\n    b) en x = -1  (libro: 3)",
    "x = sp.symbols('x')\n"
    "yp = sp.diff(x**3, x)\n"
    "print('y\\' =', yp)\n"
    "for x0, libro in [(1, 3), (-1, 3)]:\n"
    "    val = yp.subs(x, x0)\n"
    "    print(f'x={x0}: pendiente={val}, libro={libro}, coincide={val==libro}')",
    "Respuesta del libro: a) 3   b) 3")
add(8, "Determinar la pendiente y' de la tangente a y = 1/x:\n"
       "    a) en x = 1/2  (libro: -4)\n    b) en x = 1    (libro: -1)",
    "x = sp.symbols('x')\n"
    "yp = sp.diff(1/x, x)\n"
    "print('y\\' =', yp)\n"
    "for x0, libro in [(sp.Rational(1,2), -4), (1, -1)]:\n"
    "    val = yp.subs(x, x0)\n"
    "    print(f'x={x0}: pendiente={val}, libro={libro}, coincide={val==libro}')",
    "Respuesta del libro: a) -4   b) -1")
add(9, "Determinar la pendiente y' de la tangente a y = sqrt(x) en x = 2.",
    "x = sp.symbols('x', positive=True)\n"
    "yp = sp.diff(sp.sqrt(x), x)\n"
    "val = sp.simplify(yp.subs(x, 2))\n"
    "libro = sp.sqrt(2)/4\n"
    "print('y\\' =', yp)\n"
    "print(f'pendiente en x=2: {val} (= {float(val):.4f})')\n"
    "print('libro:', libro, '-> coincide:', sp.simplify(val-libro)==0)",
    "Respuesta del libro: (1/4) sqrt(2)")

# --- Ejercicios 10-49: hallar la derivada ---
add(10, "Hallar la derivada de:  y = x^4 + 3x^2 - 6",
    std(X, "x**4 + 3*x**2 - 6", "4*x**3 + 6*x"), "Respuesta del libro: 4x^3 + 6x")
add(11, "Hallar la derivada de:  y = 6x^3 - x^2",
    std(X, "6*x**3 - x**2", "18*x**2 - 2*x"), "Respuesta del libro: 18x^2 - 2x")
add(12, "Hallar la derivada de:  y = x^5/(a+b) - x^2/(a-b) - x",
    std("x = sp.symbols('x', positive=True)\na, b = sp.symbols('a b')",
        "x**5/(a+b) - x**2/(a-b) - x", "5*x**4/(a+b) - 2*x/(a-b) - 1"),
    "Respuesta del libro: 5x^4/(a+b) - 2x/(a-b) - 1")
add(13, "Hallar la derivada de:  y = (x^3 - x^2 + 1)/5",
    std(X, "(x**3 - x**2 + 1)/5", "(3*x**2 - 2*x)/5"), "Respuesta del libro: (3x^2 - 2x)/5")
add(14, "Hallar la derivada de:  y = 2a·x^3 - x^2/b + c",
    std("x = sp.symbols('x', positive=True)\na, b, c = sp.symbols('a b c')",
        "2*a*x**3 - x**2/b + c", "6*a*x**2 - 2*x/b"),
    "Respuesta del libro: 6a x^2 - 2x/b")
add(15, "Hallar la derivada de:  y = 6 x^(7/2) + 4 x^(5/2) + 2x",
    std(X, "6*x**sp.Rational(7,2) + 4*x**sp.Rational(5,2) + 2*x",
        "21*x**sp.Rational(5,2) + 10*x**sp.Rational(3,2) + 2"),
    "Respuesta del libro: 21 x^(5/2) + 10 x^(3/2) + 2")
add(16, "Hallar la derivada de:  y = sqrt(3x) + raiz_cubica(x) + 1/x",
    std(X, "sp.sqrt(3*x) + sp.cbrt(x) + 1/x",
        "sp.sqrt(3)/(2*sp.sqrt(x)) + 1/(3*sp.cbrt(x**2)) - 1/x**2"),
    "Respuesta del libro: sqrt(3)/(2 sqrt(x)) + 1/(3 x^(2/3)) - 1/x^2")
add(17, "Hallar la derivada de:  y = (x+1)^3 / x^(3/2)",
    std(X, "(x+1)**3 / x**sp.Rational(3,2)",
        "3*(x+1)**2*(x-1)/(2*x**sp.Rational(5,2))"),
    "Respuesta del libro: 3(x+1)^2 (x-1) / (2 x^(5/2))")
add(18, "Hallar la derivada de:  y = x/m + m/x + x^2/n^2 + n^2/x^2",
    std("x = sp.symbols('x', positive=True)\nm, n = sp.symbols('m n')",
        "x/m + m/x + x**2/n**2 + n**2/x**2",
        "1/m - m/x**2 + 2*x/n**2 - 2*n**2/x**3"),
    "Respuesta del libro: 1/m - m/x^2 + 2x/n^2 - 2 n^2/x^3")
add(19, "Hallar la derivada de:  y = raiz_cubica(x^2) - 2 sqrt(x) + 5",
    std(X, "sp.cbrt(x**2) - 2*sp.sqrt(x) + 5",
        "2/(3*sp.cbrt(x)) - 1/sp.sqrt(x)"),
    "Respuesta del libro: 2/(3 x^(1/3)) - 1/sqrt(x)")
add(20, "Hallar la derivada de:  y = a x^2/raiz_cubica(x) + b/(x sqrt(x)) - raiz_cubica(x)/sqrt(x)",
    std("x = sp.symbols('x', positive=True)\na, b = sp.symbols('a b')",
        "a*x**2/sp.cbrt(x) + b/(x*sp.sqrt(x)) - sp.cbrt(x)/sp.sqrt(x)",
        "sp.Rational(5,3)*a*x**sp.Rational(2,3) - sp.Rational(3,2)*b/x**sp.Rational(5,2) + sp.Rational(1,6)/x**sp.Rational(7,6)"),
    "Respuesta del libro: (5/3) a x^(2/3) - (3/2) b x^(-5/2) + (1/6) x^(-7/6)")
add(21, "Hallar la derivada de:  y = (1 + 4x^3)(1 + 2x^2)",
    std(X, "(1 + 4*x**3)*(1 + 2*x**2)", "4*x*(1 + 3*x + 10*x**3)"),
    "Respuesta del libro: 4x(1 + 3x + 10x^3)")
add(22, "Hallar la derivada de:  y = x(2x - 1)(3x + 2)",
    std(X, "x*(2*x - 1)*(3*x + 2)", "2*(9*x**2 + x - 1)"),
    "Respuesta del libro: 2(9x^2 + x - 1)")
add(23, "Hallar la derivada de:  y = (2x - 1)(x^2 - 6x + 3)",
    std(X, "(2*x - 1)*(x**2 - 6*x + 3)", "6*x**2 - 26*x + 12"),
    "Respuesta del libro: 6x^2 - 26x + 12")
add(24, "Hallar la derivada de:  y = 2x^4 / (b^3 - x^3)",
    std("x = sp.symbols('x', positive=True)\nb = sp.symbols('b')",
        "2*x**4/(b**3 - x**3)", "2*x**3*(4*b**3 - x**3)/(b**3 - x**3)**2"),
    "Respuesta del libro: 2x^3(4b^3 - x^3)/(b^3 - x^3)^2")
add(25, "Hallar la derivada de:  y = (a - x)/(a + x)",
    std("x = sp.symbols('x', positive=True)\na = sp.symbols('a')",
        "(a - x)/(a + x)", "-2*a/(a + x)**2"),
    "Respuesta del libro: -2a/(a + x)^2")
add(26, "Hallar la derivada de:  y = t^3/(1 + t^2)",
    std("t = sp.symbols('t', positive=True)", "t**3/(1 + t**2)",
        "t**2*(3 + t**2)/(1 + t**2)**2", var="t"),
    "Respuesta del libro: t^2(3 + t^2)/(1 + t^2)^2")
add(27, "Hallar la derivada de:  y = (s + 4)^2/(s + 3)",
    std("s = sp.symbols('s', positive=True)", "(s + 4)**2/(s + 3)",
        "(s + 2)*(s + 4)/(s + 3)**2", var="s"),
    "Respuesta del libro: (s + 2)(s + 4)/(s + 3)^2")
add(28, "Hallar la derivada de:  y = (x^3 + 1)/(x^2 - x - 2)",
    std(X, "(x**3 + 1)/(x**2 - x - 2)",
        "(x**4 - 2*x**3 - 6*x**2 - 2*x + 1)/(x**2 - x - 2)**2"),
    "Respuesta del libro: (x^4 - 2x^3 - 6x^2 - 2x + 1)/(x^2 - x - 2)^2")
add(29, "Hallar la derivada de:  y = x^p/(x^m - a^m)",
    std("x = sp.symbols('x', positive=True)\na, m, p = sp.symbols('a m p', positive=True)",
        "x**p/(x**m - a**m)",
        "x**(p-1)*((p - m)*x**m - p*a**m)/(x**m - a**m)**2"),
    "Respuesta del libro: x^(p-1)[(p-m)x^m - p a^m]/(x^m - a^m)^2")
add(30, "Hallar la derivada de:  y = (2x^2 - 3)^2",
    std(X, "(2*x**2 - 3)**2", "8*x*(2*x**2 - 3)"),
    "Respuesta del libro: 8x(2x^2 - 3)")
add(31, "Hallar la derivada de:  y = (x^2 + a^2)^3",
    std("x = sp.symbols('x', positive=True)\na = sp.symbols('a')",
        "(x**2 + a**2)**3", "6*x*(x**2 + a**2)**2"),
    "Respuesta del libro: 6x(x^2 + a^2)^2")
add(32, "Hallar la derivada de:  y = sqrt(x^2 + a^2)",
    std("x = sp.symbols('x', positive=True)\na = sp.symbols('a')",
        "sp.sqrt(x**2 + a**2)", "x/sp.sqrt(x**2 + a**2)"),
    "Respuesta del libro: x/sqrt(x^2 + a^2)")
add(33, "Hallar la derivada de:  y = (a + x) sqrt(a - x)",
    std("x, a = sp.symbols('x a', positive=True)",
        "(a + x)*sp.sqrt(a - x)", "(a - 3*x)/(2*sp.sqrt(a - x))"),
    "Respuesta del libro: (a - 3x)/(2 sqrt(a - x))")
add(34, "Hallar la derivada de:  y = sqrt((1 + x)/(1 - x))",
    std("x = sp.symbols('x', positive=True)",
        "sp.sqrt((1 + x)/(1 - x))", "1/((1 - x)*sp.sqrt(1 - x**2))"),
    "Respuesta del libro: 1/[(1 - x) sqrt(1 - x^2)]")
add(35, "Hallar la derivada de:  y = (2x^2 - 1)/(x sqrt(1 + x^2))",
    std(X, "(2*x**2 - 1)/(x*sp.sqrt(1 + x**2))",
        "(1 + 4*x**2)/(x**2*(1 + x**2)**sp.Rational(3,2))"),
    "Respuesta del libro: (1 + 4x^2)/(x^2 (1 + x^2)^(3/2))")
add(36, "Hallar la derivada de:  y = raiz_cubica(x^2 + x + 1)",
    std(X, "sp.cbrt(x**2 + x + 1)", "(2*x + 1)/(3*sp.cbrt((x**2 + x + 1)**2))"),
    "Respuesta del libro: (2x + 1)/(3 (x^2 + x + 1)^(2/3))")
add(37, "Hallar la derivada de:  y = (1 + raiz_cubica(x))^3",
    std(X, "(1 + sp.cbrt(x))**3", "(1 + 1/sp.cbrt(x))**2"),
    "Respuesta del libro: (1 + 1/x^(1/3))^2")
add(38, "Hallar la derivada de:  y = sqrt(x + sqrt(x + sqrt(x)))",
    std(X, "sp.sqrt(x + sp.sqrt(x + sp.sqrt(x)))", "None"),
    "Respuesta del libro: (expresion larga; ver libro)")
add(39, "Hallar la derivada de:  y = sen^2(x)",
    std("x = sp.symbols('x')", "sp.sin(x)**2", "sp.sin(2*x)"),
    "Respuesta del libro: sen 2x")
add(40, "Hallar la derivada de:  y = 2 sen(x) - cos(3x)",
    std("x = sp.symbols('x')", "2*sp.sin(x) - sp.cos(3*x)",
        "2*sp.cos(x) + 3*sp.sin(3*x)"),
    "Respuesta del libro: 2 cos x + 3 sen 3x")
add(41, "Hallar la derivada de:  y = tg(ax + b)",
    std("x = sp.symbols('x')\na, b = sp.symbols('a b')",
        "sp.tan(a*x + b)", "a/sp.cos(a*x + b)**2"),
    "Respuesta del libro: a/cos^2(ax + b)")
add(42, "Hallar la derivada de:  y = sen(x)/(1 + cos(x))",
    std("x = sp.symbols('x')", "sp.sin(x)/(1 + sp.cos(x))",
        "1/(1 + sp.cos(x))"),
    "Respuesta del libro: 1/(1 + cos x)")
add(43, "Hallar la derivada de:  y = sen(2x) cos(3x)",
    std("x = sp.symbols('x')", "sp.sin(2*x)*sp.cos(3*x)",
        "2*sp.cos(2*x)*sp.cos(3*x) - 3*sp.sin(2*x)*sp.sin(3*x)"),
    "Respuesta del libro: 2 cos 2x cos 3x - 3 sen 2x sen 3x")
add(44, "Hallar la derivada de:  y = cotg^2(5x)",
    std("x = sp.symbols('x')", "sp.cot(5*x)**2",
        "-10*sp.cot(5*x)/sp.sin(5*x)**2"),
    "Respuesta del libro: -10 cotg 5x cosec^2 5x")
add(45, "Hallar la derivada de:  y = t sen(t) + cos(t)",
    std("t = sp.symbols('t')", "t*sp.sin(t) + sp.cos(t)",
        "t*sp.cos(t)", var="t"),
    "Respuesta del libro: t cos t")
add(46, "Hallar la derivada de:  y = sen^3(t) cos(t)",
    std("t = sp.symbols('t')", "sp.sin(t)**3*sp.cos(t)",
        "sp.sin(t)**2*(3*sp.cos(t)**2 - sp.sin(t)**2)", var="t"),
    "Respuesta del libro: sen^2 t (3 cos^2 t - sen^2 t)")
add(47, "Hallar la derivada de:  y = a sqrt(cos(2x))",
    std("x = sp.symbols('x')\na = sp.symbols('a')",
        "a*sp.sqrt(sp.cos(2*x))", "-a*sp.sin(2*x)/sp.sqrt(sp.cos(2*x))"),
    "Respuesta del libro: -a sen 2x / sqrt(cos 2x)")
add(48, "Hallar la derivada de:  r = a sen^3(phi/3)",
    std("phi = sp.symbols('phi')\na = sp.symbols('a')",
        "a*sp.sin(phi/3)**3", "a*sp.sin(phi/3)**2*sp.cos(phi/3)", var="phi"),
    "Respuesta del libro: a sen^2(phi/3) cos(phi/3)")
add(49, "Hallar la derivada de:  y = (tg(x/2) + cotg(x/2))/x",
    std("x = sp.symbols('x')", "(sp.tan(x/2) + sp.cot(x/2))/x", "None"),
    "Respuesta del libro: (expresion larga; ver libro)")

add(50, "Hallar la derivada de:  y = a (1 - cos^2(x/2))^2",
    std("x = sp.symbols('x')\na = sp.symbols('a')",
        "a*(1 - sp.cos(x/2)**2)**2", "2*a*sp.sin(x/2)**3*sp.cos(x/2)"),
    "Respuesta del libro: 2a sen^3(x/2) cos(x/2)")
add(51, "Hallar la derivada de:  y = (1/2) tg^2(x)",
    std("x = sp.symbols('x')", "sp.tan(x)**2/2", "sp.tan(x)/sp.cos(x)**2"),
    "Respuesta del libro: tg x sec^2 x")
add(52, "Hallar la derivada de:  y = ln cos(x)",
    std("x = sp.symbols('x')", "sp.ln(sp.cos(x))", "-sp.tan(x)"),
    "Respuesta del libro: -tg x")
add(53, "Hallar la derivada de:  y = ln tg(x)",
    std("x = sp.symbols('x')", "sp.ln(sp.tan(x))", "2/sp.sin(2*x)"),
    "Respuesta del libro: 2/sen 2x")
add(54, "Hallar la derivada de:  y = ln sen^2(x)",
    std("x = sp.symbols('x')", "sp.ln(sp.sin(x)**2)", "2*sp.cot(x)"),
    "Respuesta del libro: 2 cotg x")
add(55, "Hallar la derivada de:  y = (tg x - 1)/sec x",
    std("x = sp.symbols('x')", "(sp.tan(x) - 1)*sp.cos(x)", "sp.sin(x) + sp.cos(x)"),
    "Respuesta del libro: sen x + cos x")
add(56, "Hallar la derivada de:  y = ln sqrt((1 + sen x)/(1 - sen x))",
    std("x = sp.symbols('x')", "sp.ln(sp.sqrt((1 + sp.sin(x))/(1 - sp.sin(x))))",
        "1/sp.cos(x)"),
    "Respuesta del libro: 1/cos x")
add(57, "Hallar la derivada de:  y = ln tg(pi/4 + x/2)",
    std("x = sp.symbols('x')", "sp.ln(sp.tan(sp.pi/4 + x/2))", "1/sp.cos(x)"),
    "Respuesta del libro: 1/cos x")
add(58, "Hallar la derivada de:  y = sen(x + a) cos(x + a)",
    std("x = sp.symbols('x')\na = sp.symbols('a')",
        "sp.sin(x + a)*sp.cos(x + a)", "sp.cos(2*(x + a))"),
    "Respuesta del libro: cos 2(x + a)")
add(59, "Hallar la derivada de:  f(x) = sen(ln x)",
    std("x = sp.symbols('x', positive=True)", "sp.sin(sp.ln(x))",
        "sp.cos(sp.ln(x))/x"),
    "Respuesta del libro: cos(ln x)/x")
add(60, "Hallar la derivada de:  f(x) = tg(ln x)",
    std("x = sp.symbols('x', positive=True)", "sp.tan(sp.ln(x))",
        "1/(x*sp.cos(sp.ln(x))**2)"),
    "Respuesta del libro: sec^2(ln x)/x")
add(61, "Hallar la derivada de:  f(x) = sen(cos x)",
    std("x = sp.symbols('x')", "sp.sin(sp.cos(x))", "-sp.sin(x)*sp.cos(sp.cos(x))"),
    "Respuesta del libro: -sen x cos(cos x)")
add(62, "Hallar la derivada de:  r = (1/3) tg^3(phi) - tg(phi) + phi",
    std("phi = sp.symbols('phi')", "sp.tan(phi)**3/3 - sp.tan(phi) + phi",
        "sp.tan(phi)**4", var="phi"),
    "Respuesta del libro: tg^4 phi")
add(63, "Hallar la derivada de:  f(x) = (x cotg x)^2",
    std("x = sp.symbols('x')", "(x*sp.cot(x))**2",
        "2*x*sp.cot(x)*(sp.cot(x) - x/sp.sin(x)**2)"),
    "Respuesta del libro: 2x cotg x (cotg x - x cosec^2 x)")
add(64, "Hallar la derivada de:  y = ln(ax + b)",
    std("x = sp.symbols('x')\na, b = sp.symbols('a b')",
        "sp.ln(a*x + b)", "a/(a*x + b)"),
    "Respuesta del libro: a/(ax + b)")
add(65, "Hallar la derivada de:  y = log_a(x^2 + 1)",
    std("x = sp.symbols('x')\na = sp.symbols('a', positive=True)",
        "sp.ln(x**2 + 1)/sp.ln(a)", "2*x/((x**2 + 1)*sp.ln(a))"),
    "Respuesta del libro: 2x/[(x^2 + 1) ln a]")
add(66, "Hallar la derivada de:  y = ln((1 + x)/(1 - x))",
    std(X, "sp.ln((1 + x)/(1 - x))", "2/(1 - x**2)"),
    "Respuesta del libro: 2/(1 - x^2)")
add(67, "Hallar la derivada de:  y = log_3(x^2 - sen x)",
    std("x = sp.symbols('x')", "sp.ln(x**2 - sp.sin(x))/sp.ln(3)",
        "(2*x - sp.cos(x))/((x**2 - sp.sin(x))*sp.ln(3))"),
    "Respuesta del libro: (2x - cos x)/[(x^2 - sen x) ln 3]")
add(68, "Hallar la derivada de:  y = ln((1 + x^2)/(1 - x^2))",
    std(X, "sp.ln((1 + x**2)/(1 - x**2))", "4*x/(1 - x**4)"),
    "Respuesta del libro: 4x/(1 - x^4)")
add(69, "Hallar la derivada de:  y = ln(x^2 + x)",
    std("x = sp.symbols('x', positive=True)", "sp.ln(x**2 + x)", "(2*x + 1)/(x**2 + x)"),
    "Respuesta del libro: (2x + 1)/(x^2 + x)")
add(70, "Hallar la derivada de:  y = ln(x^3 - 2x + 5)",
    std("x = sp.symbols('x')", "sp.ln(x**3 - 2*x + 5)", "(3*x**2 - 2)/(x**3 - 2*x + 5)"),
    "Respuesta del libro: (3x^2 - 2)/(x^3 - 2x + 5)")

XP = "x = sp.symbols('x', positive=True)"
add(71, "Hallar la derivada de:  y = x ln x",
    std(XP, "x*sp.ln(x)", "sp.ln(x) + 1"), "Respuesta del libro: ln x + 1")
add(72, "Hallar la derivada de:  y = ln^3(x)",
    std(XP, "sp.ln(x)**3", "3*sp.ln(x)**2/x"), "Respuesta del libro: 3 ln^2 x / x")
add(73, "Hallar la derivada de:  y = ln(x + sqrt(1 + x^2))",
    std("x = sp.symbols('x')", "sp.ln(x + sp.sqrt(1 + x**2))", "1/sp.sqrt(1 + x**2)"),
    "Respuesta del libro: 1/sqrt(1 + x^2)")
add(74, "Hallar la derivada de:  y = ln(ln x)",
    std(XP, "sp.ln(sp.ln(x))", "1/(x*sp.ln(x))"), "Respuesta del libro: 1/(x ln x)")
add(75, "Hallar la derivada de:  f(x) = ln sqrt((1 + x)/(1 - x))",
    std(XP, "sp.ln(sp.sqrt((1 + x)/(1 - x)))", "1/(1 - x**2)"),
    "Respuesta del libro: 1/(1 - x^2)")
add(76, "Hallar la derivada de:  f(x) = ln((sqrt(x^2+1) - x)/(sqrt(x^2+1) + x))",
    std("x = sp.symbols('x')",
        "sp.ln((sp.sqrt(x**2+1) - x)/(sp.sqrt(x**2+1) + x))", "-2/sp.sqrt(1 + x**2)"),
    "Respuesta del libro: -2/sqrt(1 + x^2)")
add(77, "Hallar la derivada de:  y = sqrt(a^2+x^2) - a ln((a + sqrt(a^2+x^2))/x)",
    std("x, a = sp.symbols('x a', positive=True)",
        "sp.sqrt(a**2+x**2) - a*sp.ln((a + sp.sqrt(a**2+x**2))/x)",
        "sp.sqrt(a**2+x**2)/x"),
    "Respuesta del libro: sqrt(a^2+x^2)/x")
add(78, "Hallar la derivada de:  y = ln(x + sqrt(x^2+a^2)) - sqrt(x^2+a^2)/x",
    std("x, a = sp.symbols('x a', positive=True)",
        "sp.ln(x + sp.sqrt(x**2+a**2)) - sp.sqrt(x**2+a**2)/x",
        "sp.sqrt(x**2+a**2)/x**2"),
    "Respuesta del libro: sqrt(x^2+a^2)/x^2")
add(79, "Hallar la derivada de:  y = -cos x/(2 sen^2 x) + (1/2) ln tg(x/2)",
    std("x = sp.symbols('x')",
        "-sp.cos(x)/(2*sp.sin(x)**2) + sp.ln(sp.tan(x/2))/2", "1/sp.sin(x)**3"),
    "Respuesta del libro: 1/sen^3 x")
add(80, "Hallar la derivada de:  y = sen x/(2 cos^2 x)",
    std("x = sp.symbols('x')", "sp.sin(x)/(2*sp.cos(x)**2)",
        "(1 + sp.sin(x)**2)/(2*sp.cos(x)**3)"),
    "Respuesta del libro: (1 + sen^2 x)/(2 cos^3 x)")
add(81, "Hallar la derivada de:  y = (1/2) tg^2 x + ln cos x",
    std("x = sp.symbols('x')", "sp.tan(x)**2/2 + sp.ln(sp.cos(x))", "sp.tan(x)**3"),
    "Respuesta del libro: tg^3 x")
add(82, "Hallar la derivada de:  y = e^(ax)",
    std("x = sp.symbols('x')\na = sp.symbols('a')", "sp.exp(a*x)", "a*sp.exp(a*x)"),
    "Respuesta del libro: a e^(ax)")
add(83, "Hallar la derivada de:  y = e^(4x+5)",
    std("x = sp.symbols('x')", "sp.exp(4*x + 5)", "4*sp.exp(4*x + 5)"),
    "Respuesta del libro: 4 e^(4x+5)")
add(84, "Hallar la derivada de:  y = a^(x^2)",
    std("x = sp.symbols('x')\na = sp.symbols('a', positive=True)",
        "a**(x**2)", "2*x*a**(x**2)*sp.ln(a)"),
    "Respuesta del libro: 2x a^(x^2) ln a")
add(85, "Hallar la derivada de:  y = 7^(x^2+2x)",
    std("x = sp.symbols('x')", "7**(x**2 + 2*x)", "2*(x + 1)*7**(x**2 + 2*x)*sp.ln(7)"),
    "Respuesta del libro: 2(x+1) 7^(x^2+2x) ln 7")
add(86, "Hallar la derivada de:  y = c^(a^2 - x^2)",
    std("x, a = sp.symbols('x a')\nc = sp.symbols('c', positive=True)",
        "c**(a**2 - x**2)", "-2*x*c**(a**2 - x**2)*sp.ln(c)"),
    "Respuesta del libro: -2x c^(a^2-x^2) ln c")
add(87, "Hallar la derivada de:  y = a e^(sqrt(x))",
    std("x = sp.symbols('x', positive=True)\na = sp.symbols('a')",
        "a*sp.exp(sp.sqrt(x))", "a/(2*sp.sqrt(x))*sp.exp(sp.sqrt(x))"),
    "Respuesta del libro: a/(2 sqrt(x)) e^(sqrt(x))")
add(88, "Hallar la derivada de:  r = a^(theta)",
    std("theta = sp.symbols('theta')\na = sp.symbols('a', positive=True)",
        "a**theta", "a**theta*sp.ln(a)", var="theta"),
    "Respuesta del libro: a^theta ln a")
add(89, "Hallar la derivada de:  r = a^(ln theta)",
    std("theta = sp.symbols('theta', positive=True)\na = sp.symbols('a', positive=True)",
        "a**sp.ln(theta)", "a**sp.ln(theta)*sp.ln(a)/theta", var="theta"),
    "Respuesta del libro: a^(ln theta) ln a / theta")
add(90, "Hallar la derivada de:  y = e^x (1 - x^2)",
    std("x = sp.symbols('x')", "sp.exp(x)*(1 - x**2)", "sp.exp(x)*(1 - 2*x - x**2)"),
    "Respuesta del libro: e^x (1 - 2x - x^2)")
add(91, "Hallar la derivada de:  y = (e^x - 1)/(e^x + 1)",
    std("x = sp.symbols('x')", "(sp.exp(x) - 1)/(sp.exp(x) + 1)",
        "2*sp.exp(x)/(sp.exp(x) + 1)**2"),
    "Respuesta del libro: 2 e^x/(e^x + 1)^2")
add(92, "Hallar la derivada de:  y = ln(e^x/(1 + e^x))",
    std("x = sp.symbols('x')", "sp.ln(sp.exp(x)/(1 + sp.exp(x)))", "1/(1 + sp.exp(x))"),
    "Respuesta del libro: 1/(1 + e^x)")
add(93, "Hallar la derivada de:  y = (a/2)(e^(x/a) - e^(-x/a))",
    std("x = sp.symbols('x')\na = sp.symbols('a', positive=True)",
        "a/2*(sp.exp(x/a) - sp.exp(-x/a))", "(sp.exp(x/a) + sp.exp(-x/a))/2"),
    "Respuesta del libro: (1/2)(e^(x/a) + e^(-x/a))")
add(94, "Hallar la derivada de:  y = e^(sen x)",
    std("x = sp.symbols('x')", "sp.exp(sp.sin(x))", "sp.cos(x)*sp.exp(sp.sin(x))"),
    "Respuesta del libro: cos x e^(sen x)")
add(95, "Hallar la derivada de:  y = a^(tg nx)",
    std("x = sp.symbols('x')\na = sp.symbols('a', positive=True)\nn = sp.symbols('n')",
        "a**sp.tan(n*x)", "n*a**sp.tan(n*x)*sp.ln(a)/sp.cos(n*x)**2"),
    "Respuesta del libro: n a^(tg nx) sec^2(nx) ln a")
add(96, "Hallar la derivada de:  y = e^(cos x) sen x",
    std("x = sp.symbols('x')", "sp.exp(sp.cos(x))*sp.sin(x)",
        "sp.exp(sp.cos(x))*(sp.cos(x) - sp.sin(x)**2)"),
    "Respuesta del libro: e^(cos x)(cos x - sen^2 x)")
add(97, "Hallar la derivada de:  y = e^x ln sen x",
    std("x = sp.symbols('x')", "sp.exp(x)*sp.ln(sp.sin(x))",
        "sp.exp(x)*(sp.cot(x) + sp.ln(sp.sin(x)))"),
    "Respuesta del libro: e^x (cotg x + ln sen x)")
add(98, "Hallar la derivada de:  y = x^n e^(sen x)",
    std("x = sp.symbols('x', positive=True)\nn = sp.symbols('n')",
        "x**n*sp.exp(sp.sin(x))", "x**(n-1)*sp.exp(sp.sin(x))*(n + x*sp.cos(x))"),
    "Respuesta del libro: x^(n-1) e^(sen x)(n + x cos x)")
add(99, "Hallar la derivada de:  y = x^x",
    std(XP, "x**x", "x**x*(sp.ln(x) + 1)"), "Respuesta del libro: x^x (ln x + 1)")
add(100, "Hallar la derivada de:  y = x^(1/x)",
    std(XP, "x**(1/x)", "x**(1/x)*(1 - sp.ln(x))/x**2"),
    "Respuesta del libro: x^(1/x) (1 - ln x)/x^2")
add(101, "Hallar la derivada de:  y = x^(ln x)",
    std(XP, "x**sp.ln(x)", "x**(sp.ln(x) - 1)*2*sp.ln(x)"),
    "Respuesta del libro: x^(ln x - 1) ln(x^2)")
add(102, "Hallar la derivada de:  y = e^(x^x)",
    std(XP, "sp.exp(x**x)", "sp.exp(x**x)*(1 + sp.ln(x))*x**x"),
    "Respuesta del libro: e^(x^x) (1 + ln x) x^x")
add(103, "Hallar la derivada de:  y = (x/n)^(nx)",
    std("x, n = sp.symbols('x n', positive=True)",
        "(x/n)**(n*x)", "n*(x/n)**(n*x)*(1 + sp.ln(x/n))"),
    "Respuesta del libro: n (x/n)^(nx) (1 + ln(x/n))")
add(104, "Hallar la derivada de:  y = x^(sen x)",
    std(XP, "x**sp.sin(x)", "x**sp.sin(x)*(sp.sin(x)/x + sp.cos(x)*sp.ln(x))"),
    "Respuesta del libro: x^(sen x) (sen x / x + ln x cos x)")
add(105, "Hallar la derivada de:  y = (sen x)^x",
    std("x = sp.symbols('x')", "sp.sin(x)**x",
        "sp.sin(x)**x*(sp.ln(sp.sin(x)) + x*sp.cot(x))"),
    "Respuesta del libro: (sen x)^x (ln sen x + x cotg x)")
add(106, "Hallar la derivada de:  y = (sen x)^(tg x)",
    std("x = sp.symbols('x')", "sp.sin(x)**sp.tan(x)",
        "sp.sin(x)**sp.tan(x)*(1 + sp.ln(sp.sin(x))/sp.cos(x)**2)"),
    "Respuesta del libro: (sen x)^(tg x) (1 + sec^2 x ln sen x)")
add(107, "Hallar la derivada de:  y = tg((1 - e^x)/(1 + e^x))",
    std("x = sp.symbols('x')", "sp.tan((1 - sp.exp(x))/(1 + sp.exp(x)))",
        "-2*sp.exp(x)/((1 + sp.exp(x))**2*sp.cos((1 - sp.exp(x))/(1 + sp.exp(x)))**2)"),
    "Respuesta del libro: -2 e^x / [(1 + e^x)^2 cos^2((1-e^x)/(1+e^x))]")
add(108, "Hallar la derivada de:  y = sen(sqrt(1 - 2^x))",
    std("x = sp.symbols('x', negative=True)", "sp.sin(sp.sqrt(1 - 2**x))",
        "-2**x*sp.ln(2)*sp.cos(sp.sqrt(1 - 2**x))/(2*sp.sqrt(1 - 2**x))"),
    "Respuesta del libro: -2^x ln 2 cos(sqrt(1-2^x)) / (2 sqrt(1-2^x))")
add(109, "Hallar la derivada de:  y = 10^(x tg x)",
    std("x = sp.symbols('x')", "10**(x*sp.tan(x))",
        "10**(x*sp.tan(x))*sp.ln(10)*(sp.tan(x) + x/sp.cos(x)**2)"),
    "Respuesta del libro: 10^(x tg x) ln 10 (tg x + x/cos^2 x)")

# --- Pág. 135: diferenciación logarítmica e inversas trigonométricas ---
add(110, "Hallar la derivada (diferenciacion logaritmica) de:\n"
         "    y = raiz_cubica( x(x^2+1)/(x-1)^2 )",
    std("x = sp.symbols('x', positive=True)",
        "(x*(x**2+1)/(x-1)**2)**sp.Rational(1,3)",
        "(x*(x**2+1)/(x-1)**2)**sp.Rational(1,3)/3*(1/x + 2*x/(x**2+1) - 2/(x-1))"),
    "Respuesta del libro: (1/3) y (1/x + 2x/(x^2+1) - 2/(x-1))")
add(111, "Hallar la derivada de:  y = (x+1)^3 (x-2)^(3/4) / (x-3)^(2/5)",
    std("x = sp.symbols('x', positive=True)",
        "(x+1)**3*(x-2)**sp.Rational(3,4)/(x-3)**sp.Rational(2,5)",
        "(x+1)**3*(x-2)**sp.Rational(3,4)/(x-3)**sp.Rational(2,5)"
        "*(3/(x+1) + 3/(4*(x-2)) - 2/(5*(x-3)))"),
    "Respuesta del libro: y (3/(x+1) + 3/(4(x-2)) - 2/(5(x-3)))")
add(112, "Hallar la derivada de:  y = (x+1)^2 / ((x+2)^3 (x+3)^4)",
    std("x = sp.symbols('x', positive=True)",
        "(x+1)**2/((x+2)**3*(x+3)**4)",
        "-(x+1)*(5*x**2+14*x+5)/((x+2)**4*(x+3)**5)"),
    "Respuesta del libro: -(x+1)(5x^2+14x+5)/((x+2)^4 (x+3)^5)")
add(113, "Hallar la derivada de:  y = (x-1)^(2/5) / ((x-2)^(3/4) (x-3)^(7/3))",
    std("x = sp.symbols('x', positive=True)",
        "(x-1)**sp.Rational(2,5)/((x-2)**sp.Rational(3,4)*(x-3)**sp.Rational(7,3))",
        "(x-1)**sp.Rational(2,5)/((x-2)**sp.Rational(3,4)*(x-3)**sp.Rational(7,3))"
        "*(2/(5*(x-1)) - 3/(4*(x-2)) - 7/(3*(x-3)))"),
    "Respuesta del libro: y (2/(5(x-1)) - 3/(4(x-2)) - 7/(3(x-3)))")
add(114, "Hallar la derivada de:  y = x(1+x^2)/sqrt(1-x^2)",
    std("x = sp.symbols('x', positive=True)", "x*(1+x**2)/sp.sqrt(1-x**2)",
        "(1+3*x**2-2*x**4)/(1-x**2)**sp.Rational(3,2)"),
    "Respuesta del libro: (1+3x^2-2x^4)/(1-x^2)^(3/2)")
add(115, "Hallar la derivada de:  y = x^5 (a+3x)^3 (a-2x)^2",
    std("x = sp.symbols('x', positive=True)\na = sp.symbols('a')",
        "x**5*(a+3*x)**3*(a-2*x)**2",
        "5*x**4*(a+3*x)**2*(a-2*x)*(a**2+2*a*x-12*x**2)"),
    "Respuesta del libro: 5x^4 (a+3x)^2 (a-2x)(a^2+2ax-12x^2)")
add(116, "Hallar la derivada de:  y = arcsen(x/a)",
    std("x = sp.symbols('x')\na = sp.symbols('a', positive=True)",
        "sp.asin(x/a)", "1/sp.sqrt(a**2-x**2)"),
    "Respuesta del libro: 1/sqrt(a^2-x^2)")
add(117, "Hallar la derivada de:  y = (arcsen x)^2",
    std("x = sp.symbols('x')", "sp.asin(x)**2", "2*sp.asin(x)/sp.sqrt(1-x**2)"),
    "Respuesta del libro: 2 arcsen x / sqrt(1-x^2)")
add(118, "Hallar la derivada de:  y = arctg(x^2+1)",
    std("x = sp.symbols('x')", "sp.atan(x**2+1)", "2*x/(1+(x**2+1)**2)"),
    "Respuesta del libro: 2x/(1+(x^2+1)^2)")
add(119, "Hallar la derivada de:  y = arctg(2x/(1-x^2))",
    std("x = sp.symbols('x')", "sp.atan(2*x/(1-x**2))", "2/(1+x**2)"),
    "Respuesta del libro: 2/(1+x^2)")
add(120, "Hallar la derivada de:  y = arccos(x^2)",
    std("x = sp.symbols('x')", "sp.acos(x**2)", "-2*x/sp.sqrt(1-x**4)"),
    "Respuesta del libro: -2x/sqrt(1-x^4)")
add(121, "Hallar la derivada de:  y = arccos(x)/x",
    std("x = sp.symbols('x', positive=True)", "sp.acos(x)/x",
        "-(x + sp.sqrt(1-x**2)*sp.acos(x))/(x**2*sp.sqrt(1-x**2))"),
    "Respuesta del libro: -(x + sqrt(1-x^2) arccos x)/(x^2 sqrt(1-x^2))")
add(122, "Hallar la derivada de:  y = arcsen((x+1)/sqrt(2))",
    std("x = sp.symbols('x')", "sp.asin((x+1)/sp.sqrt(2))",
        "1/sp.sqrt(1-2*x-x**2)"),
    "Respuesta del libro: 1/sqrt(1-2x-x^2)")
add(123, "Hallar la derivada de:  y = x sqrt(a^2-x^2) + a^2 arcsen(x/a)",
    std("x = sp.symbols('x')\na = sp.symbols('a', positive=True)",
        "x*sp.sqrt(a**2-x**2) + a**2*sp.asin(x/a)", "2*sp.sqrt(a**2-x**2)"),
    "Respuesta del libro: 2 sqrt(a^2-x^2)")
add(124, "Hallar la derivada de:  y = sqrt(a^2-x^2) + a arcsen(x/a)",
    std("x = sp.symbols('x')\na = sp.symbols('a', positive=True)",
        "sp.sqrt(a**2-x**2) + a*sp.asin(x/a)", "sp.sqrt((a-x)/(a+x))"),
    "Respuesta del libro: sqrt((a-x)/(a+x))")
add(125, "Hallar la derivada de:  u = arctg((v+a)/(1-a v))   (respecto a v)",
    std("v = sp.symbols('v')\na = sp.symbols('a')",
        "sp.atan((v+a)/(1-a*v))", "1/(1+v**2)", var="v"),
    "Respuesta del libro: 1/(1+v^2)")
add(126, "Hallar la derivada de:  y = (1/sqrt(3)) arctg(x sqrt(3)/(1-x^2))",
    std("x = sp.symbols('x')", "sp.atan(x*sp.sqrt(3)/(1-x**2))/sp.sqrt(3)",
        "(x**2+1)/(x**4+x**2+1)"),
    "Respuesta del libro: (x^2+1)/(x^4+x^2+1)")
add(127, "Hallar la derivada de:  y = x arcsen x",
    std("x = sp.symbols('x')", "x*sp.asin(x)", "sp.asin(x) + x/sp.sqrt(1-x**2)"),
    "Respuesta del libro: arcsen x + x/sqrt(1-x^2)")
add(128, "Hallar la derivada de:  f(x) = arccos(ln x)",
    std("x = sp.symbols('x', positive=True)", "sp.acos(sp.ln(x))",
        "-1/(x*sp.sqrt(1-sp.ln(x)**2))"),
    "Respuesta del libro: -1/(x sqrt(1-ln^2 x))")
add(129, "Hallar la derivada de:  f(x) = arcsen(sqrt(sen x))",
    std("x = sp.symbols('x')", "sp.asin(sp.sqrt(sp.sin(x)))",
        "sp.cos(x)/(2*sp.sqrt(sp.sin(x)-sp.sin(x)**2))"),
    "Respuesta del libro: cos x/(2 sqrt(sen x - sen^2 x))")
add(130, "Hallar la derivada de:  y = arctg(sqrt((1-cos x)/(1+cos x)))   (0 < x < pi)",
    "import random\n"
    "x = sp.symbols('x')\n"
    "y = sp.atan(sp.sqrt((1 - sp.cos(x))/(1 + sp.cos(x))))\n"
    "yp = sp.simplify(sp.diff(y, x))\n"
    "print('y  =', y)\n"
    "print(\"y' =\", yp)\n"
    "print('Libro  = 1/2   (valido en 0 < x < pi)')\n"
    "ok = all(abs(complex(yp.subs(x, random.uniform(0.2, 3.0)).evalf()) - 0.5) < 1e-9\n"
    "         for _ in range(20))\n"
    "print('¿Coincide con el libro (en 0<x<pi)?', ok)",
    "Respuesta del libro: 1/2   (para 0 < x < pi)")
add(131, "Hallar la derivada de:  y = e^(arctg x)",
    std("x = sp.symbols('x')", "sp.exp(sp.atan(x))", "sp.exp(sp.atan(x))/(1+x**2)"),
    "Respuesta del libro: e^(arctg x)/(1+x^2)")
add(132, "Hallar la derivada de:  y = arctg((e^x - e^(-x))/2)",
    std("x = sp.symbols('x')", "sp.atan((sp.exp(x)-sp.exp(-x))/2)",
        "2/(sp.exp(x)+sp.exp(-x))"),
    "Respuesta del libro: 2/(e^x + e^(-x))")
add(133, "Hallar la derivada de:  y = x^(arcsen x)",
    std("x = sp.symbols('x', positive=True)", "x**sp.asin(x)",
        "x**sp.asin(x)*(sp.asin(x)/x + sp.ln(x)/sp.sqrt(1-x**2))"),
    "Respuesta del libro: x^(arcsen x) (arcsen x / x + ln x / sqrt(1-x^2))")
add(134, "Hallar la derivada de:  y = arcsen(sen x)\n"
         "    (resultado: +1 en cuadrantes I y IV; -1 en II y III)",
    std("x = sp.symbols('x')", "sp.asin(sp.sin(x))",
        "sp.cos(x)/sp.Abs(sp.cos(x))"),
    "Respuesta del libro: cos x/|cos x|  (+-1 segun el cuadrante)")
add(135, "Hallar la derivada de:  y = arctg(4 sen x/(3 + 5 cos x))",
    std("x = sp.symbols('x')", "sp.atan(4*sp.sin(x)/(3+5*sp.cos(x)))",
        "4/(5+3*sp.cos(x))"),
    "Respuesta del libro: 4/(5+3 cos x)")

# --- Pág. 136: más derivadas (log + arctg) ---
add(136, "Hallar la derivada de:  y = arctg(a/x) + ln sqrt((x-a)/(x+a))",
    std("x, a = sp.symbols('x a', positive=True)",
        "sp.atan(a/x) + sp.ln(sp.sqrt((x-a)/(x+a)))", "2*a**3/(x**4-a**4)"),
    "Respuesta del libro: 2a^3/(x^4-a^4)")
add(137, "Hallar la derivada de:  y = (1/4) ln((1+x)/(1-x)) - (1/2) arctg x",
    std("x = sp.symbols('x', positive=True)",
        "sp.ln(((1+x)/(1-x))**sp.Rational(1,4)) - sp.atan(x)/2", "x**2/(1-x**4)"),
    "Respuesta del libro: x^2/(1-x^4)")
add(138, "Hallar la derivada de:  y = (3x^2-1)/(3x^3) + ln sqrt(1+x^2) + arctg x",
    std("x = sp.symbols('x', positive=True)",
        "(3*x**2-1)/(3*x**3) + sp.ln(sp.sqrt(1+x**2)) + sp.atan(x)",
        "(x**5+1)/(x**6+x**4)"),
    "Respuesta del libro: (x^5+1)/(x^6+x^4)")
add(139, "Hallar la derivada de:  y = (1/3) ln((x+1)/sqrt(x^2-x+1)) + (1/sqrt 3) arctg((2x-1)/sqrt 3)",
    std("x = sp.symbols('x', positive=True)",
        "sp.ln((x+1)/sp.sqrt(x**2-x+1))/3 + sp.atan((2*x-1)/sp.sqrt(3))/sp.sqrt(3)",
        "1/(x**3+1)"),
    "Respuesta del libro: 1/(x^3+1)")
add(140, "Hallar la derivada de:  y = ln((1+x sqrt2+x^2)/(1-x sqrt2+x^2)) + 2 arctg(x sqrt2/(1-x^2))",
    std("x = sp.symbols('x', positive=True)",
        "sp.ln((1+x*sp.sqrt(2)+x**2)/(1-x*sp.sqrt(2)+x**2)) + 2*sp.atan(x*sp.sqrt(2)/(1-x**2))",
        "4*sp.sqrt(2)/(1+x**4)"),
    "Respuesta del libro: 4 sqrt2/(1+x^4)")
add(141, "Hallar la derivada de:  y = arccos((x^(2n)-1)/(x^(2n)+1))",
    std("x = sp.symbols('x', positive=True)\nn = sp.symbols('n', positive=True)",
        "sp.acos((x**(2*n)-1)/(x**(2*n)+1))", "-2*n*x**n/(x*(x**(2*n)+1))"),
    "Respuesta del libro: -2n|x|^n/(x(x^(2n)+1))")

# --- Pág. 136-137: derivación de funciones implícitas (dy/dx) ---
XY = "x, y = sp.symbols('x y')"
add(142, "Hallar dy/dx de la funcion implicita:  y^2 = 4px",
    imp(XY + "\np = sp.symbols('p')", "y**2 - 4*p*x", "2*p/y"),
    "Respuesta del libro: dy/dx = 2p/y")
add(143, "Hallar dy/dx de la funcion implicita:  x^2 + y^2 = a^2",
    imp(XY + "\na = sp.symbols('a')", "x**2 + y**2 - a**2", "-x/y"),
    "Respuesta del libro: dy/dx = -x/y")
add(144, "Hallar dy/dx de la funcion implicita:  b^2 x^2 + a^2 y^2 = a^2 b^2",
    imp(XY + "\na, b = sp.symbols('a b')", "b**2*x**2 + a**2*y**2 - a**2*b**2",
        "-b**2*x/(a**2*y)"),
    "Respuesta del libro: dy/dx = -b^2 x/(a^2 y)")
add(145, "Hallar dy/dx de la funcion implicita:  y^3 - 3y + 2ax = 0",
    imp(XY + "\na = sp.symbols('a')", "y**3 - 3*y + 2*a*x", "2*a/(3*(1 - y**2))"),
    "Respuesta del libro: dy/dx = 2a/(3(1-y^2))")
add(146, "Hallar dy/dx de la funcion implicita:  sqrt(x) + sqrt(y) = sqrt(a)",
    imp("x, y = sp.symbols('x y', positive=True)\na = sp.symbols('a', positive=True)",
        "sp.sqrt(x) + sp.sqrt(y) - sp.sqrt(a)", "-sp.sqrt(y/x)"),
    "Respuesta del libro: dy/dx = -sqrt(y/x)")
add(147, "Hallar dy/dx de la funcion implicita:  x^(2/3) + y^(2/3) = a^(2/3)",
    imp("x, y = sp.symbols('x y', positive=True)\na = sp.symbols('a', positive=True)",
        "x**sp.Rational(2,3) + y**sp.Rational(2,3) - a**sp.Rational(2,3)",
        "-(y/x)**sp.Rational(1,3)"),
    "Respuesta del libro: dy/dx = -raiz_cubica(y/x)")
add(148, "Hallar dy/dx de la funcion implicita:  y^2 - 2xy + b^2 = 0",
    imp(XY + "\nb = sp.symbols('b')", "y**2 - 2*x*y + b**2", "y/(y - x)"),
    "Respuesta del libro: dy/dx = y/(y-x)")
add(149, "Hallar dy/dx de la funcion implicita:  x^3 + y^3 - 3axy = 0",
    imp(XY + "\na = sp.symbols('a')", "x**3 + y**3 - 3*a*x*y", "(a*y - x**2)/(y**2 - a*x)"),
    "Respuesta del libro: dy/dx = (ay - x^2)/(y^2 - ax)")
add(150, "Hallar dy/dx de la funcion implicita:  y = cos(x + y)",
    imp(XY, "y - sp.cos(x + y)", "-sp.sin(x + y)/(1 + sp.sin(x + y))"),
    "Respuesta del libro: dy/dx = -sen(x+y)/(1+sen(x+y))")
add(151, "Hallar dy/dx de la funcion implicita:  cos(xy) = x",
    imp(XY, "sp.cos(x*y) - x", "-(1 + y*sp.sin(x*y))/(x*sp.sin(x*y))"),
    "Respuesta del libro: dy/dx = -(1 + y sen(xy))/(x sen(xy))")

# --- Pág. 137: derivación de funciones dadas paramétricamente ---
TAB = "t, a, b = sp.symbols('t a b')"
add(152, "Hallar dy/dx de la curva parametrica:  x = a cos t,  y = b sen t",
    par(TAB, "a*sp.cos(t)", "b*sp.sin(t)", "-b/a*sp.cot(t)"),
    "Respuesta del libro: dy/dx = -(b/a) cotg t")
add(153, "Hallar dy/dx de la curva parametrica:  x = a(t - sen t),  y = a(1 - cos t)",
    par(TAB, "a*(t - sp.sin(t))", "a*(1 - sp.cos(t))", "sp.cot(t/2)"),
    "Respuesta del libro: dy/dx = cotg(t/2)")
add(154, "Hallar dy/dx de la curva parametrica:  x = a cos^3 t,  y = b sen^3 t",
    par(TAB, "a*sp.cos(t)**3", "b*sp.sin(t)**3", "-b/a*sp.tan(t)"),
    "Respuesta del libro: dy/dx = -(b/a) tg t")
add(155, "Hallar dy/dx de la curva parametrica (folio de Descartes):\n"
         "    x = 3at/(1+t^3),  y = 3a t^2/(1+t^3)",
    par(TAB, "3*a*t/(1+t**3)", "3*a*t**2/(1+t**3)", "t*(t**3 - 2)/(2*t**3 - 1)"),
    "Respuesta del libro: dy/dx = t(t^3-2)/(2t^3-1)")
add(156, "Demostrar que du/dv = tg 2s  si:  u = 2 ln cotg s,  v = tg s + cotg s\n"
         "    (se trata como curva parametrica con parametro s: x=v, y=u)",
    "s = sp.symbols('s')\n"
    "x_t = sp.tan(s) + sp.cot(s)\n"
    "y_t = 2*sp.ln(sp.cot(s))\n"
    "respuesta_libro = sp.tan(2*s)\n"
    "resolver_parametrica(x_t, y_t, s, respuesta_libro)",
    "Respuesta del libro: du/dv = tg 2s")
add(157, "Pendiente de la tangente a la curva  x = cos t, y = sen t  en el punto\n"
         "    x = -1/2, y = sqrt(3)/2  (es decir t = 2pi/3).",
    par("t = sp.symbols('t')", "sp.cos(t)", "sp.sin(t)",
        "1/sp.sqrt(3)", t0="2*sp.pi/3"),
    "Respuesta del libro: 1/sqrt(3)")
add(158, "Pendiente de la tangente a la curva  x = 2 cos t, y = sen t  en el punto\n"
         "    x = 1, y = sqrt(3)/2  (es decir t = pi/3).",
    par("t = sp.symbols('t')", "2*sp.cos(t)", "sp.sin(t)",
        "-sp.sqrt(3)/6", t0="sp.pi/3"),
    "Respuesta del libro: -sqrt(3)/6  (= -1/(2 sqrt 3))")
add(159, "Pendiente de la tangente a la cicloide  x = a(t - sen t), y = a(1 - cos t)\n"
         "    cuando t = pi/2.",
    par(TAB, "a*(t - sp.sin(t))", "a*(1 - sp.cos(t))", "1", t0="sp.pi/2"),
    "Respuesta del libro: 1")
add(160, "Pendiente de la tangente a la astroide  x = a cos^3 t, y = a sen^3 t\n"
         "    cuando t = pi/4.",
    par(TAB, "a*sp.cos(t)**3", "a*sp.sin(t)**3", "-1", t0="sp.pi/4"),
    "Respuesta del libro: -1")

# --- Pág. 137: diferenciales (dy = y' dx) ---
add(162, "Hallar la diferencial de:  y = (a^2 - x^2)^5",
    dif("x = sp.symbols('x')\na = sp.symbols('a')", "(a**2 - x**2)**5",
        "-10*x*(a**2 - x**2)**4"),
    "Respuesta del libro: dy = -10x(a^2-x^2)^4 dx")
add(163, "Hallar la diferencial de:  y = sqrt(1 + x^2)",
    dif("x = sp.symbols('x')", "sp.sqrt(1 + x**2)", "x/sp.sqrt(1 + x**2)"),
    "Respuesta del libro: dy = x dx / sqrt(1+x^2)")
add(164, "Hallar la diferencial de:  y = (1/3) tg^3 x + tg x",
    dif("x = sp.symbols('x')", "sp.tan(x)**3/3 + sp.tan(x)", "1/sp.cos(x)**4"),
    "Respuesta del libro: dy = sec^4 x dx")
add(165, "Hallar la diferencial de:  y = x ln x/(1-x) + ln(1-x)",
    dif("x = sp.symbols('x', positive=True)", "x*sp.ln(x)/(1-x) + sp.ln(1-x)",
        "sp.ln(x)/(1-x)**2"),
    "Respuesta del libro: dy = ln x dx /(1-x)^2")

# --- Pág. 137: incrementos y diferenciales (valores numericos) ---
add(166, "Para y = 2x^2 - x, en x = 1 con Dx = 0.01, hallar el incremento Dy y la diferencial dy.",
    "x = sp.symbols('x')\nf = 2*x**2 - x\nx0, dx = sp.Integer(1), sp.Rational(1,100)\n"
    "Dy = f.subs(x, x0+dx) - f.subs(x, x0)\ndy = sp.diff(f, x).subs(x, x0)*dx\n"
    "print('Delta y =', float(Dy), '  dy =', float(dy))\n"
    "print('Libro: Delta y=0.0302, dy=0.03 ->',\n"
    "      abs(float(Dy)-0.0302)<1e-6 and abs(float(dy)-0.03)<1e-9)",
    "Respuesta del libro: Delta y = 0.0302,  dy = 0.03")
add(167, "Para y = x^3 + 2x, en x = -1 con Dx = 0.02, hallar Dy y dy.",
    "x = sp.symbols('x')\nf = x**3 + 2*x\nx0, dx = sp.Integer(-1), sp.Rational(2,100)\n"
    "Dy = f.subs(x, x0+dx) - f.subs(x, x0)\ndy = sp.diff(f, x).subs(x, x0)*dx\n"
    "print('Delta y =', float(Dy), '  dy =', float(dy))\n"
    "print('Libro: Delta y=0.098808, dy=0.1 ->',\n"
    "      abs(float(Dy)-0.098808)<1e-6 and abs(float(dy)-0.1)<1e-9)",
    "Respuesta del libro: Delta y = 0.098808,  dy = 0.1")
add(168, "Para y = sen x, en x = pi/3 con Dx = pi/18, hallar dy.",
    "x = sp.symbols('x')\ndy = sp.cos(x).subs(x, sp.pi/3)*(sp.pi/18)\n"
    "print('dy =', dy, '=', float(dy))\n"
    "print('Libro: dy = pi/36 ~ 0.0873 ->', abs(float(dy)-float(sp.pi/36))<1e-9)",
    "Respuesta del libro: dy = pi/36 ~ 0.0873")

# --- Pág. 137-138: derivadas de ordenes superiores (orden concreto) ---
add(172, "Hallar y'' de:  y = 3x^3 - 2x^2 + 5x - 1",
    orden("x = sp.symbols('x')", "3*x**3 - 2*x**2 + 5*x - 1", 2, "18*x - 4"),
    "Respuesta del libro: y'' = 18x - 4")
add(173, "Hallar y''' de:  y = raiz_quinta(x^3)  (= x^(3/5))",
    orden("x = sp.symbols('x', positive=True)", "x**sp.Rational(3,5)", 3,
          "sp.Rational(42,125)*x**sp.Rational(-12,5)"),
    "Respuesta del libro: y''' = (42/125) x^(-12/5)")
add(174, "Hallar y^(6) de:  y = x^6",
    orden("x = sp.symbols('x')", "x**6", 6, "sp.factorial(6)"),
    "Respuesta del libro: y^(6) = 6! = 720")
add(175, "Hallar y'' de:  y = C/x^n",
    orden("x = sp.symbols('x', positive=True)\nC, n = sp.symbols('C n', positive=True)",
          "C/x**n", 2, "n*(n+1)*C/x**(n+2)"),
    "Respuesta del libro: y'' = n(n+1) C / x^(n+2)")
add(176, "Hallar y'' de:  y = sqrt(a^2 - x^2)",
    orden("x = sp.symbols('x')\na = sp.symbols('a', positive=True)",
          "sp.sqrt(a**2 - x**2)", 2, "-a**2/(a**2 - x**2)**sp.Rational(3,2)"),
    "Respuesta del libro: y'' = -a^2/(a^2-x^2)^(3/2)")
add(177, "Hallar y^(4) de:  y = 2 sqrt(x)",
    orden("x = sp.symbols('x', positive=True)", "2*sp.sqrt(x)", 4,
          "-sp.Rational(15,8)*x**sp.Rational(-7,2)"),
    "Respuesta del libro: y^(4) = -15/(8 x^(7/2))")
add(178, "Hallar y''' de:  y = a x^2 + b x + c",
    orden("x = sp.symbols('x')\na, b, c = sp.symbols('a b c')",
          "a*x**2 + b*x + c", 3, "0"),
    "Respuesta del libro: y''' = 0")
add(179, "Hallar f^(IV) de:  f(x) = ln(x+1)",
    orden("x = sp.symbols('x')", "sp.ln(x+1)", 4, "-6/(x+1)**4"),
    "Respuesta del libro: f^(IV) = -6/(x+1)^4")
add(180, "Hallar y''' de:  y = tg x",
    orden("x = sp.symbols('x')", "sp.tan(x)", 3,
          "6/sp.cos(x)**4 - 4/sp.cos(x)**2"),
    "Respuesta del libro: y''' = 6 sec^4 x - 4 sec^2 x")
add(181, "Hallar y''' de:  y = ln sen x",
    orden("x = sp.symbols('x')", "sp.ln(sp.sin(x))", 3,
          "2*sp.cos(x)/sp.sin(x)**3"),
    "Respuesta del libro: y''' = 2 cotg x cosec^2 x")
add(182, "Comprobar que f''(x) = 3 f(x)^5 - f(x)  para  f(x) = sqrt(sec 2x)",
    "x = sp.symbols('x')\nf = sp.sqrt(1/sp.cos(2*x))\n"
    "f2 = sp.simplify(sp.diff(f, x, 2))\nrel = f2 - (3*f**5 - f)\n"
    "print('f   =', f)\nprint(\"f'' =\", f2)\n"
    "print('Libro: f\\'\\' = 3 f^5 - f')\n"
    "print('¿Coincide?', abs(complex(rel.subs(x, 0.3).evalf())) < 1e-9)",
    "Respuesta del libro: f'' = 3 f^5 - f")
add(183, "Hallar y^(IV) de:  y = x^3/(1-x)",
    orden("x = sp.symbols('x')", "x**3/(1-x)", 4, "sp.factorial(4)/(1-x)**5"),
    "Respuesta del libro: y^(IV) = 24/(1-x)^5")
add(184, "Hallar d^3p/dq^3 de:  p = (q^2 + a^2) arctg(q/a)",
    orden("q = sp.symbols('q')\na = sp.symbols('a', positive=True)",
          "(q**2 + a**2)*sp.atan(q/a)", 3, "4*a**3/(a**2 + q**2)**2").replace(", x,", ", q,"),
    "Respuesta del libro: d^3p/dq^3 = 4a^3/(a^2+q^2)^2")
add(185, "Hallar y'' de:  y = (a/2)(e^(x/a) + e^(-x/a))   (resultado: y/a^2)",
    orden("x = sp.symbols('x')\na = sp.symbols('a', positive=True)",
          "a/2*(sp.exp(x/a) + sp.exp(-x/a))", 2,
          "(a/2*(sp.exp(x/a) + sp.exp(-x/a)))/a**2"),
    "Respuesta del libro: y'' = y/a^2")

# --- Pág. 138: derivada de orden n (n simbolico) ---
add(186, "Hallar la derivada de orden n de:  y = cos(ax)",
    ordenn("x = sp.symbols('x')\na = sp.symbols('a', positive=True)",
           "sp.cos(a*x)", "a**n*sp.cos(a*x + n*sp.pi/2)"),
    "Respuesta del libro: y^(n) = a^n cos(ax + n pi/2)")
add(187, "Hallar la derivada de orden n de:  y = a^x",
    ordenn("x = sp.symbols('x')\na = sp.symbols('a', positive=True)",
           "a**x", "a**x*sp.ln(a)**n"),
    "Respuesta del libro: y^(n) = a^x (ln a)^n")
add(189, "Hallar la derivada de orden n de:  y = (1-x)/(1+x)",
    ordenn("x = sp.symbols('x')", "(1-x)/(1+x)",
           "2*(-1)**n*sp.factorial(n)/(1+x)**(n+1)"),
    "Respuesta del libro: y^(n) = 2(-1)^n n!/(1+x)^(n+1)")
add(190, "Hallar la derivada de orden n de:  y = x e^x",
    ordenn("x = sp.symbols('x')", "x*sp.exp(x)", "sp.exp(x)*(x + n)"),
    "Respuesta del libro: y^(n) = e^x (x + n)")
add(192, "Hallar la derivada de orden n de:  y = sen^2 x",
    ordenn("x = sp.symbols('x')", "sp.sin(x)**2",
           "-2**(n-1)*sp.cos(2*x + n*sp.pi/2)"),
    "Respuesta del libro: y^(n) = -2^(n-1) cos(2x + n pi/2)")
add(193, "Hallar la derivada de orden n de:  y = x sen x",
    ordenn("x = sp.symbols('x')", "x*sp.sin(x)",
           "x*sp.sin(x + n*sp.pi/2) - n*sp.cos(x + n*sp.pi/2)"),
    "Respuesta del libro: y^(n) = x sen(x + n pi/2) - n cos(x + n pi/2)")
add(194, "Demostrar que  y'' - 2y' + 2y = 0  para  y = e^x sen x",
    "x = sp.symbols('x')\ny = sp.exp(x)*sp.sin(x)\n"
    "expr = sp.simplify(sp.diff(y, x, 2) - 2*sp.diff(y, x) + 2*y)\n"
    "print('y = e^x sen x')\nprint(\"y'' - 2y' + 2y =\", expr)\n"
    "print('¿Es 0?', expr == 0)",
    "Respuesta del libro: y'' - 2y' + 2y = 0")

# --- Pág. 138: segunda derivada de funciones implicitas ---
add(195, "Hallar d^2y/dx^2 de:  y^2 = 4ax",
    imp2("x, y = sp.symbols('x y')\na = sp.symbols('a')", "y**2 - 4*a*x",
         "-4*a**2/y**3"),
    "Respuesta del libro: d^2y/dx^2 = -4a^2/y^3")
add(196, "Hallar d^2y/dx^2 de:  b^2 x^2 + a^2 y^2 = a^2 b^2",
    imp2("x, y = sp.symbols('x y')\na, b = sp.symbols('a b')",
         "b**2*x**2 + a**2*y**2 - a**2*b**2", "-b**4/(a**2*y**3)"),
    "Respuesta del libro: d^2y/dx^2 = -b^4/(a^2 y^3)")
add(197, "Hallar d^2y/dx^2 de:  x^2 + y^2 = r^2",
    imp2("x, y = sp.symbols('x y')\nr = sp.symbols('r')",
         "x**2 + y**2 - r**2", "-r**2/y**3"),
    "Respuesta del libro: d^2y/dx^2 = -r^2/y^3")

for n, enun, body, resp in R:
    contenido = CABECERA.format(n=n, enun=enun, resp_libro_doc=resp, body=body)
    ruta = os.path.join(AQUI, f"ej_{n:03d}.py")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido)

print(f"Generados {len(R)} archivos ej_*.py")
