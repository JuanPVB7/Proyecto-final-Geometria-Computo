"""Resultados compartidos de la cónica 1, calculados con las funciones del sitio."""
import numpy as np
import sympy as sp
from funciones import (x, y, u, v, coeficientes, clasificar_conica,
                       angulo_rotacion, rotar_ecuacion, matriz_rotacion, a_xy)

ecuacion = 7*x**2 - 6*sp.sqrt(3)*x*y + 13*y**2 - 16
A, B, C, D, E, F = coeficientes(ecuacion)
tipo = clasificar_conica(A, B, C)
discriminante = sp.simplify(B**2 - 4*A*C)
theta = sp.simplify(angulo_rotacion(A, B, C))
rotada = rotar_ecuacion(ecuacion, theta)
termino_derecho = -rotada.subs({u: 0, v: 0})
canonica = sp.expand((rotada + termino_derecho) / termino_derecho)

# Para esta cónica el semieje mayor está sobre u y el menor sobre v.
a = sp.sqrt(1 / canonica.coeff(u, 2))
b = sp.sqrt(1 / canonica.coeff(v, 2))
assert a >= b > 0
c = sp.sqrt(a**2 - b**2)
excentricidad = sp.simplify(c / a)
centro = a_xy((0, 0), theta)
vertices_uv = [(a, 0), (-a, 0)]
covertices_uv = [(0, b), (0, -b)]
focos_uv = [(c, 0), (-c, 0)]
vertices = [a_xy(p, theta) for p in vertices_uv]
covertices = [a_xy(p, theta) for p in covertices_uv]
focos = [a_xy(p, theta) for p in focos_uv]
eje_focal = sp.Eq(y, sp.simplify(sp.tan(theta))*x)
area_exacta = sp.simplify(sp.pi*a*b)
R = matriz_rotacion(theta)

N_CURVA = 720
t = np.linspace(0, 2*np.pi, N_CURVA, endpoint=False)
canonica_puntos = np.vstack([float(a)*np.cos(t), float(b)*np.sin(t)])
girada = R @ canonica_puntos
funcion = sp.lambdify((x, y), ecuacion, "numpy")
residuos = funcion(girada[0], girada[1])
error_rotacion = np.abs(residuos).max()
focos_num = np.array([[float(z) for z in p] for p in focos])
d1 = np.linalg.norm(girada.T - focos_num[0], axis=1)
d2 = np.linalg.norm(girada.T - focos_num[1], axis=1)
suma_distancias = d1 + d2
error_focal = np.abs(suma_distancias - 2*float(a)).max()
