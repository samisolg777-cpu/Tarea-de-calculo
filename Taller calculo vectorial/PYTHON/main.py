from sympy import Limit, Symbol, sin, cos, limit, oo, symbols

# -------------------------------------------------------------------------
# Definición de variables simbólicas
# -------------------------------------------------------------------------
x, y, z, m, u = symbols("x y z m u")

print("=" * 60)
print("VERIFICACIÓN DE LÍMITES MULTIVARIABLES (PUNTO 1)")
print("=" * 60)

# -------------------------------------------------------------------------
# Ejercicio a) lim (x,y)->(0,0) (3x^2 - y^2) / (x^2 + y^2)
# -------------------------------------------------------------------------
print("\n--- EJERCICIO A ---")
expr_a = (3 * x**2 - y**2) / (x**2 + y**2)

# Trayectoria 1: y = 0
lim_a_t1 = limit(expr_a.subs(y, 0), x, 0)
# Trayectoria 2: x = 0
lim_a_t2 = limit(expr_a.subs(x, 0), y, 0)

print(f"Trayectoria 1 (y = 0): {lim_a_t1}")
print(f"Trayectoria 2 (x = 0): {lim_a_t2}")
print(
    f"Resultado: {'El límite NO existe' if lim_a_t1 != lim_a_t2 else 'Existe'}"
)


# -------------------------------------------------------------------------
# Ejercicio b) lim (x,y)->(2,-1) (x^2*y + x*y^2) / (x^2 - y^2)
# -------------------------------------------------------------------------
print("\n--- EJERCICIO B ---")
expr_b = (x**2 * y + x * y**2) / (x**2 - y**2)

# Sustitución directa calculando límites iterados continuos
lim_b = expr_b.subs({x: 2, y: -1})

print(f"Sustitución directa en (2, -1): {lim_b}")
print(f"Resultado: El límite existe y es {lim_b}")


# -------------------------------------------------------------------------
# Ejercicio c) lim (x,y)->(0,0) (x*y^2) / (x^2 + y^4)
# -------------------------------------------------------------------------
print("\n--- EJERCICIO C ---")
expr_c = (x * y**2) / (x**2 + y**4)

# Trayectoria parabólica: x = m * y^2
expr_c_parabola = expr_c.subs(x, m * y**2).simplify()
lim_c_m = limit(expr_c_parabola, y, 0)

print(f"Trayectoria x = m*y^2 simplificada: {expr_c_parabola}")
print(f"Límite según la pendiente m: {lim_c_m}")
print(
    "Resultado: El límite NO existe (depende del parámetro m de la trayectoria)"
)


# -------------------------------------------------------------------------
# Ejercicio d) lim (x,y)->(0,0) (x^2*y) / (x^2 + y^2)
# -------------------------------------------------------------------------
print("\n--- EJERCICIO D ---")
# Demostración del límite en coordenadas polares para verificación simbólica
# x = r*cos(t), y = r*sin(t)
r, t = symbols("r t", real=True, positive=True)
expr_d_polar = ((r * cos(t)) ** 2 * (r * sin(t))) / (
    (r * cos(t)) ** 2 + (r * sin(t)) ** 2
).simplify()
lim_d_polar = limit(expr_d_polar, r, 0)

print(f"Expresión en polares: {expr_d_polar}")
print(f"Límite cuando r -> 0: {lim_d_polar}")
print(f"Resultado: El límite existe por compresión y es {lim_d_polar}")


# -------------------------------------------------------------------------
# Ejercicio e) lim (x,y)->(0,0) sin(x^2 + y^2) / (x^2 + y^2)
# -------------------------------------------------------------------------
print("\n--- EJERCICIO E ---")
# Cambio de variable: u = x^2 + y^2
expr_e_u = sin(u) / u
lim_e = limit(expr_e_u, u, 0)

print(f"Límite equivalente en 1D: lim_(u->0) sin(u)/u")
print(f"Resultado: El límite existe y es {lim_e}")


# -------------------------------------------------------------------------
# Ejercicio f) lim (x,y,z)->(0,0,0) (xy + yz + zx) / (x^2 + y^2 + z^2)
# -------------------------------------------------------------------------
print("\n--- EJERCICIO F ---")
expr_f = (x * y + y * z + z * x) / (x**2 + y**2 + z**2)

# Trayectoria 1: y = 0, z = 0 (eje x)
lim_f_t1 = limit(expr_f.subs({y: 0, z: 0}), x, 0)

# Trayectoria 2: x = y = z (recta diagonal)
lim_f_t2 = limit(expr_f.subs({y: x, z: x}).simplify(), x, 0)

print(f"Trayectoria 1 (Eje X: y=0, z=0): {lim_f_t1}")
print(f"Trayectoria 2 (Diagonal: x=y=z): {lim_f_t2}")
print(
    f"Resultado: {'El límite NO existe' if lim_f_t1 != lim_f_t2 else 'Existe'}"
)


