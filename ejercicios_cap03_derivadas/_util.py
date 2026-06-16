"""
Utilidades compartidas por los ejercicios del capítulo.
Cada ej_NNN.py importa `resolver` para calcular y mostrar la derivada
y compararla con la respuesta impresa en el libro.
"""
import sympy as sp


def iguales(a, b):
    """True si a y b son matemáticamente iguales.

    Primero lo intenta de forma simbólica; si SymPy no logra simplificar
    (p. ej. por ramas de raíces), recurre a una comprobación numérica
    evaluando la diferencia en varios puntos del dominio.
    """
    if a is None or b is None:
        return None
    if sp.simplify(a - b) == 0:
        return True
    if sp.simplify(sp.trigsimp(sp.expand_trig(a - b))) == 0:
        return True
    # Respaldo numérico: la diferencia debe ser ~0 en puntos del dominio.
    # Se muestrean varios rangos y se descartan los puntos donde la expresión
    # sale del dominio (resultado complejo o no evaluable).
    import random
    diff = a - b
    simbolos = sorted(diff.free_symbols, key=str)
    validos = aciertos = 0
    for lo, hi in [(0.15, 0.85), (1.5, 2.5), (3.5, 6.0)]:
        for _ in range(15):
            valores = {s: random.uniform(lo, hi) for s in simbolos}
            try:
                v = complex(diff.evalf(subs=valores))
            except Exception:
                continue
            if abs(v.imag) > 1e-6:        # fuera del dominio real
                continue
            validos += 1
            if abs(v) < 1e-9:
                aciertos += 1
    return validos >= 5 and aciertos == validos


def resolver_implicita(F, x, y, respuesta_libro=None):
    """Para una ecuación implícita F(x, y) = 0, calcula dy/dx con idiff."""
    dydx = sp.simplify(sp.idiff(F, y, x))
    print("Ecuación: ", sp.Eq(F, 0))
    print("dy/dx =", dydx)
    if respuesta_libro is not None:
        print("Libro =", respuesta_libro)
        print("¿Coincide con el libro?", iguales(dydx, respuesta_libro))
    else:
        print("Libro = (transcripción dudosa por el escaneo; REVISAR)")
    return dydx


def resolver_parametrica(x_t, y_t, t, respuesta_libro=None, t0=None):
    """Para x = x(t), y = y(t), calcula dy/dx = (dy/dt)/(dx/dt).

    Si se da t0, evalúa la pendiente en ese valor del parámetro.
    """
    dydx = sp.simplify(sp.diff(y_t, t) / sp.diff(x_t, t))
    print("x(t) =", x_t)
    print("y(t) =", y_t)
    print("dy/dx =", dydx)
    objetivo = dydx
    if t0 is not None:
        objetivo = sp.simplify(dydx.subs(t, t0))
        print(f"En t = {t0}:  dy/dx =", objetivo)
    if respuesta_libro is not None:
        print("Libro =", respuesta_libro)
        print("¿Coincide con el libro?", iguales(objetivo, respuesta_libro))
    else:
        print("Libro = (transcripción dudosa por el escaneo; REVISAR)")
    return objetivo


def resolver_diferencial(y, x, coef_libro=None):
    """Diferencial dy = y'(x) dx. Compara el coeficiente y'(x) con el libro."""
    yp = sp.simplify(sp.diff(y, x))
    print("y  =", y)
    print("dy =", f"({yp}) dx")
    if coef_libro is not None:
        print("Libro: dy =", f"({coef_libro}) dx")
        print("¿Coincide con el libro?", iguales(yp, coef_libro))
    else:
        print("Libro = (transcripción dudosa por el escaneo; REVISAR)")
    return yp


def resolver_orden(y, x, k, respuesta_libro=None):
    """Derivada de orden k (un número concreto: 2, 3, 4, ...)."""
    der = sp.simplify(sp.diff(y, x, k))
    print("y  =", y)
    print(f"y^({k}) =", der)
    if respuesta_libro is not None:
        print("Libro =", respuesta_libro)
        print("¿Coincide con el libro?", iguales(der, respuesta_libro))
    else:
        print("Libro = (transcripción dudosa por el escaneo; REVISAR)")
    return der


def resolver_orden_n(y, x, n, formula_libro):
    """Derivada de orden n (simbólico).  Verifica la fórmula del libro
    comprobando que coincide con la derivada real para n = 1, 2, 3, 4."""
    print("y  =", y)
    print("Formula del libro para y^(n):", formula_libro)
    ok = True
    for k in range(1, 5):
        real = sp.simplify(sp.diff(y, x, k))
        formula_k = sp.simplify(formula_libro.subs(n, k))
        coincide = iguales(real, formula_k)
        print(f"  n={k}: real={real}  formula={formula_k}  ->", coincide)
        ok = ok and bool(coincide)
    print("¿Coincide con el libro (n=1..4)?", ok)
    return ok


def resolver_implicita2(F, x, y, respuesta_libro=None):
    """Segunda derivada d^2y/dx^2 de una funcion implicita F(x, y) = 0.

    La respuesta del libro suele estar simplificada usando la propia ecuacion
    de la curva, por eso la verificacion es numerica SOBRE la curva: se eligen
    valores de x, se resuelve F(x, y) = 0 para y, y se comparan ambas formulas.
    """
    import random
    d2 = sp.simplify(sp.idiff(F, y, x, 2))
    print("Ecuación: ", sp.Eq(F, 0))
    print("d2y/dx2 =", d2)
    if respuesta_libro is None:
        print("Libro = (transcripción dudosa por el escaneo; REVISAR)")
        return d2
    print("Libro =", respuesta_libro)
    params = (F.free_symbols | d2.free_symbols
              | getattr(respuesta_libro, "free_symbols", set())) - {x, y}
    ok = True
    comprob = 0
    for _ in range(60):
        sub = {p: random.uniform(0.5, 2.0) for p in params}
        x0 = random.uniform(0.5, 2.0)
        try:
            sols = sp.solve(F.subs(sub).subs(x, x0), y)
        except Exception:
            continue
        for y0 in sols:
            try:
                y0c = complex(y0)
            except (TypeError, ValueError):
                continue
            if abs(y0c.imag) > 1e-9:
                continue
            pt = {x: x0, y: y0c.real}
            try:
                va = complex(sp.sympify(d2).subs(sub).subs(pt).evalf())
                vb = complex(sp.sympify(respuesta_libro).subs(sub).subs(pt).evalf())
            except Exception:
                continue
            comprob += 1
            if abs(va - vb) > 1e-6 * (1 + abs(va)):
                ok = False
    print("¿Coincide con el libro (sobre la curva)?", ok and comprob >= 3)
    return d2


def resolver(y, var, respuesta_libro=None, nombre="y"):
    """Calcula la derivada de `y` respecto a `var`, la muestra y la compara."""
    yp = sp.simplify(sp.diff(y, var))
    print(f"{nombre}  =", y)
    print(f"{nombre}' =", yp)
    if respuesta_libro is not None:
        print("Libro  =", respuesta_libro)
        print("¿Coincide con el libro?", iguales(yp, respuesta_libro))
    else:
        print("Libro  = (transcripción dudosa por el escaneo; REVISAR)")
    return yp
