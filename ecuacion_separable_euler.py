"""
Hybridge — Ecuaciones diferenciales con Python
Alumno: Alonso Irazoqui Placencia

Problema
--------
Ecuación diferencial separable (problema de valor inicial):

    dy/dt = t * y,      y(0) = 1

1) Se resuelve analíticamente por separación de variables:

       dy / y = t dt
       ∫ dy / y = ∫ t dt
       ln|y| = t² / 2 + C
       y(t) = K · e^(t² / 2)          (K = ±e^C)
       y(0) = 1  ->  K = 1
       y(t) = e^(t² / 2)              <- solución exacta

2) Se aproxima con el método de Euler en t ∈ [0, 1] con paso h = 0.2:

       y_{n+1} = y_n + h · f(t_n, y_n),     f(t, y) = t · y

3) Se comparan ambas soluciones (tabla de errores y gráfica).

Ejecutar:
    python ecuacion_separable_euler.py

Solo usa la biblioteca estándar de Python. Si matplotlib está instalado,
además guarda la gráfica "grafica_euler_vs_exacta.png".
"""

import math
from pathlib import Path

# ---------------------------------------------------------------------------
# Datos del problema
# ---------------------------------------------------------------------------
T0 = 0.0   # inicio del intervalo
TF = 1.0   # fin del intervalo
Y0 = 1.0   # condición inicial y(0) = 1
H = 0.2    # tamaño de paso


def f(t, y):
    """Lado derecho de la ecuación: dy/dt = f(t, y) = t · y."""
    return t * y


def solucion_exacta(t):
    """Solución obtenida por separación de variables: y(t) = e^(t²/2)."""
    return math.exp(t ** 2 / 2)


def metodo_euler(f, t0, y0, tf, h):
    """
    Aproxima la solución de dy/dt = f(t, y), y(t0) = y0 en [t0, tf]
    con el método de Euler y paso h.

    Devuelve dos listas: los tiempos t_n y las aproximaciones y_n.
    """
    n_pasos = round((tf - t0) / h)   # (1 - 0) / 0.2 = 5 pasos
    ts = [t0]
    ys = [y0]
    for n in range(n_pasos):
        t_n, y_n = ts[-1], ys[-1]
        y_siguiente = y_n + h * f(t_n, y_n)   # y_{n+1} = y_n + h·f(t_n, y_n)
        ys.append(y_siguiente)
        # t se calcula como t0 + (n+1)·h para no acumular errores de redondeo
        ts.append(t0 + (n + 1) * h)
    return ts, ys


def mostrar_solucion_analitica():
    print("=" * 72)
    print(" Hybridge · EDO separable y método de Euler")
    print(" Alumno: Alonso Irazoqui Placencia")
    print("=" * 72)
    print()
    print("Problema:  dy/dt = t·y,   y(0) = 1,   t ∈ [0, 1],   h = 0.2")
    print()
    print("1) Solución analítica (separación de variables)")
    print("   dy/y = t dt")
    print("   ∫ dy/y = ∫ t dt   ->   ln|y| = t²/2 + C")
    print("   y = K·e^(t²/2);   y(0) = 1  ->  K = 1")
    print("   Solución exacta:  y(t) = e^(t²/2)")
    print()


def mostrar_pasos_euler(ts, ys):
    print("2) Método de Euler:  y_{n+1} = y_n + h·(t_n·y_n)")
    for n in range(len(ts) - 1):
        print(
            f"   y{n + 1} = {ys[n]:.6f} + {H}·({ts[n]:.1f}·{ys[n]:.6f})"
            f" = {ys[n + 1]:.6f}"
        )
    print()


def mostrar_tabla(ts, ys):
    print("3) Comparación Euler vs. solución exacta")
    encabezado = (
        f"{'n':>2} | {'t_n':>4} | {'Euler y_n':>10} | {'Exacta y(t_n)':>13} |"
        f" {'Error abs.':>10} | {'Error rel.':>10}"
    )
    print(encabezado)
    print("-" * len(encabezado))
    for n, (t, y_aprox) in enumerate(zip(ts, ys)):
        y_real = solucion_exacta(t)
        error_abs = abs(y_real - y_aprox)
        error_rel = error_abs / abs(y_real) * 100
        print(
            f"{n:>2} | {t:>4.1f} | {y_aprox:>10.6f} | {y_real:>13.6f} |"
            f" {error_abs:>10.6f} | {error_rel:>9.4f}%"
        )
    print()


def guardar_grafica(ts, ys):
    """Dibuja la solución exacta y la de Euler (solo si hay matplotlib)."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib no está instalado: se omite la gráfica.")
        print("Para generarla:  pip install matplotlib")
        return

    # Curva exacta con muchos puntos para que se vea suave
    t_fino = [T0 + i * (TF - T0) / 200 for i in range(201)]
    y_fino = [solucion_exacta(t) for t in t_fino]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(t_fino, y_fino, label="Exacta: y(t) = e^(t²/2)", linewidth=2)
    ax.plot(ts, ys, "o--", label=f"Euler (h = {H})", linewidth=1.5)
    ax.set_title("dy/dt = t·y,  y(0) = 1  —  Hybridge · Alonso Irazoqui Placencia")
    ax.set_xlabel("t")
    ax.set_ylabel("y(t)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()

    ruta = Path(__file__).with_name("grafica_euler_vs_exacta.png")
    fig.savefig(ruta, dpi=150)
    print(f"Gráfica guardada en: {ruta.name}")


def main():
    mostrar_solucion_analitica()
    ts, ys = metodo_euler(f, T0, Y0, TF, H)
    mostrar_pasos_euler(ts, ys)
    mostrar_tabla(ts, ys)
    guardar_grafica(ts, ys)


if __name__ == "__main__":
    main()
