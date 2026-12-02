"""Herramientas para clasificar, rotar y representar cónicas en el plano.

La clasificación por discriminante identifica el tipo de la parte cuadrática;
no distingue por sí sola todos los posibles casos degenerados.
Los ángulos de este archivo se expresan en RADIANES.
"""
import numpy as np
import sympy as sp

x, y, u, v = sp.symbols("x y u v", real=True)


def validar_coeficientes(A, B, C):
    """Valida coeficientes numéricos reales y una parte cuadrática no nula."""
    for valor in (A, B, C):
        if isinstance(valor, bool) or not isinstance(valor, (int, float, sp.Expr)):
            raise TypeError("Los coeficientes deben ser números reales")
        try:
            numero = float(valor)
        except (TypeError, ValueError):
            raise TypeError("Los coeficientes deben ser números reales")
        if not np.isfinite(numero):
            raise ValueError("Los coeficientes deben ser finitos")
    if all(sp.sympify(valor).is_zero for valor in (A, B, C)):
        raise ValueError("A, B y C no pueden ser cero simultáneamente")


def coeficientes(expresion):
    """Extrae A, B, C, D, E, F de un polinomio de grado dos en x e y."""
    P = sp.Poly(sp.expand(expresion), x, y)
    if P.total_degree() != 2:
        raise ValueError("La expresión debe ser un polinomio de grado dos")
    monomios = [x**2, x*y, y**2, x, y, 1]
    return [P.coeff_monomial(m) for m in monomios]


def clasificar_conica(A, B, C):
    """Regresa el tipo según B**2 - 4*A*C, para coeficientes reales."""
    validar_coeficientes(A, B, C)
    discriminante = sp.simplify(B**2 - 4*A*C)
    if discriminante < 0:
        return "elipse"
    elif discriminante.is_zero:
        return "parábola"
    else:
        return "hipérbola"


def angulo_rotacion(A, B, C):
    """Ángulo en radianes que elimina xy. Conserva las entradas exactas."""
    validar_coeficientes(A, B, C)
    if sp.sympify(B).is_zero:
        return sp.Integer(0)
    if sp.simplify(A-C).is_zero:
        return sp.pi / 4
    return sp.atan(sp.sympify(B) / (A-C)) / 2


def matriz_rotacion(theta):
    """Matriz numérica 2 x 2 para un ángulo real theta en radianes."""
    try:
        t = float(theta)
    except (TypeError, ValueError):
        raise TypeError("theta debe ser un ángulo real en radianes")
    if not np.isfinite(t):
        raise ValueError("theta debe ser finito")
    return np.array([[np.cos(t), -np.sin(t)],
                     [np.sin(t), np.cos(t)]])


def rotar_ecuacion(expresion, theta):
    """Sustituye simultáneamente x e y por las coordenadas rotadas u y v."""
    return sp.simplify(sp.expand(expresion.subs({
        x: u*sp.cos(theta) - v*sp.sin(theta),
        y: u*sp.sin(theta) + v*sp.cos(theta)
    }, simultaneous=True)))


def a_xy(punto, theta):
    """Convierte un punto (u, v) a (x, y), conservando valores exactos."""
    if len(punto) != 2:
        raise ValueError("El punto debe tener dos coordenadas")
    R = sp.Matrix([[sp.cos(theta), -sp.sin(theta)],
                   [sp.sin(theta), sp.cos(theta)]])
    return tuple(sp.simplify(R * sp.Matrix(punto)))


def plano_cartesiano(ax, limite=3):
    """Prepara ejes en el origen, con igual escala y cuadrícula."""
    ax.spines["left"].set_position("zero")
    ax.spines["bottom"].set_position("zero")
    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    ax.set_xlim(-limite, limite)
    ax.set_ylim(-limite, limite)
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.25)
    ax.set_xlabel("x", loc="right")
    ax.set_ylabel("y", loc="top", rotation=0)
    return ax
