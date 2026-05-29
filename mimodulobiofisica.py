"""
MiModuloBiofisica.py
====================
Módulo de biofísica con herramientas matemáticas para:
  1. Derivar ecuaciones matemáticas simbólicamente.
  2. Ajustar curvas de Michaelis-Menten a datos experimentales.

Dependencias: sympy, numpy, scipy
Instalar con: pip install sympy numpy scipy
"""

# ── Importaciones ─────────────────────────────────────────────────────────────
from sympy import symbols, diff, sympify, pretty, latex
import numpy as np
from scipy.optimize import curve_fit


# ══════════════════════════════════════════════════════════════════════════════
# FUNCIÓN 1 — Derivar
# ══════════════════════════════════════════════════════════════════════════════

def derivar(ecuacion: str, variable: str = "x", orden: int = 1) -> dict:
    """
    Calcula la derivada simbólica de una ecuación matemática.

    Parámetros
    ----------
    ecuacion : str
        Ecuación escrita como texto, ej. "x**3 + 2*x - 1"
        Operadores válidos: +  -  *  **  /  sin  cos  exp  log  sqrt
    variable : str
        Variable respecto a la cual derivar (por defecto 'x').
    orden : int
        Orden de la derivada: 1 = primera, 2 = segunda, etc.

    Retorna
    -------
    dict con:
        'original'  → ecuación original como texto
        'derivada'  → objeto simbólico de SymPy (se puede seguir operando)
        'expresion' → derivada legible con símbolos matemáticos
        'latex'     → derivada en formato LaTeX para informes
    """
    var = symbols(variable)
    expr = sympify(ecuacion)
    resultado = diff(expr, var, orden)

    return {
        "original":  str(expr),
        "derivada":  resultado,
        "expresion": str(resultado),
        "latex":     latex(resultado),
    }


# ══════════════════════════════════════════════════════════════════════════════
# FUNCIÓN 2 — Ajuste Michaelis-Menten
# ══════════════════════════════════════════════════════════════════════════════

def _michaelis_menten(S, Vmax, Km):
    """Ecuación de Michaelis-Menten: v = Vmax * S / (Km + S)"""
    return (Vmax * S) / (Km + S)


def ajustar_michaelis(concentraciones, velocidades) -> dict:
    """
    Ajusta la curva de Michaelis-Menten a datos experimentales.

    La ecuación usada es:
        v = Vmax * [S] / (Km + [S])

    Parámetros
    ----------
    concentraciones : list o array
        Concentraciones de sustrato [S] (µM, mM, etc.)
    velocidades : list o array
        Velocidades de reacción experimentales (µmol/min, etc.)

    Retorna
    -------
    dict con:
        'Vmax'          → velocidad máxima ajustada
        'Km'            → constante de Michaelis ajustada
        'Vmax_error'    → error estándar de Vmax
        'Km_error'      → error estándar de Km
        'R2'            → coeficiente de determinación (bondad del ajuste)
        'S_curva'       → eje X de la curva ajustada (para graficar)
        'v_curva'       → eje Y de la curva ajustada (para graficar)
    """
    S = np.array(concentraciones, dtype=float)
    v = np.array(velocidades,     dtype=float)

    # Valores iniciales automáticos
    p0 = [max(v), np.median(S)]

    # Ajuste no lineal por mínimos cuadrados
    params, covarianza = curve_fit(_michaelis_menten, S, v, p0=p0, maxfev=10000)
    Vmax, Km = params
    errores  = np.sqrt(np.diag(covarianza))

    # Coeficiente R²
    v_pred = _michaelis_menten(S, Vmax, Km)
    ss_res = np.sum((v - v_pred) ** 2)
    ss_tot = np.sum((v - np.mean(v)) ** 2)
    R2 = 1 - ss_res / ss_tot

    # Curva suave para graficar
    S_curva = np.linspace(0, max(S) * 1.2, 200)
    v_curva = _michaelis_menten(S_curva, Vmax, Km)

    return {
        "Vmax":       round(Vmax, 4),
        "Km":         round(Km,   4),
        "Vmax_error": round(errores[0], 4),
        "Km_error":   round(errores[1], 4),
        "R2":         round(R2, 4),
        "S_curva":    S_curva,
        "v_curva":    v_curva,
    }