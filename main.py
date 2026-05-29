"""
main.py
=======
Script principal que usa el módulo MiModuloBiofisica.
Le pregunta al usuario qué ecuación derivar y muestra el resultado.
"""

import mimodulobiofisica as bio

print("=" * 50)
print("       MiModuloBiofisica — Menú principal")
print("=" * 50)
print("\n¿Qué deseas hacer?")
print("  1. Derivar una ecuación")
print("  2. Ajuste de Michaelis-Menten")
opcion = input("\nElige una opción (1 o 2): ").strip()


# ── OPCIÓN 1: Derivar ─────────────────────────────────────────

if opcion == "1":
    print("\n FUNCIÓN: derivar()")
    print("─" * 40)
    print("Escribe la ecuación usando:")
    print("  x**2  → x²       sin(x), cos(x), tan(x)")
    print("  exp(x) → eˣ      log(x) → ln(x)   sqrt(x) → √x")
    print("─" * 40)

    ecuacion = input("Ingresa la ecuación f(x): ").strip()
    print("\n¿Qué derivada quieres calcular?")
    print("  → Escribe SOLO el número: 1, 2, 3 ...")
    print("  → Ejemplo: escribe  1  para la primera derivada")
    orden_raw = input("Orden de la derivada: ").strip()
    # Extraer solo dígitos por si el usuario escribe "4grado", "2da", etc.
    solo_numero = "".join(filter(str.isdigit, orden_raw))
    orden = int(solo_numero) if solo_numero else 1

    try:
        res = bio.derivar(ecuacion, orden=orden)
        print("\n Resultado:")
        print(f"  f(x)   = {res['original']}")
        print(f"  f'(x)  = {res['expresion']}")
        print(f"  LaTeX  = {res['latex']}")
    except Exception as e:
        print(f"\n Error al procesar la ecuación: {e}")
        print("   Revisa que esté bien escrita, ej: x**3 + 2*x - 1")


# ── OPCIÓN 2: Michaelis-Menten ────────────────────────────────

elif opcion == "2":
    print("\n FUNCIÓN: ajustar_michaelis()")
    print("─" * 40)
    print("Ingresa los datos separados por comas.")

    try:
        s_input = input("Concentraciones [S] (ej: 0.5, 1, 2, 4, 8): ")
        v_input = input("Velocidades   v  (ej: 1.2, 2.1, 3.5, 5.0, 6.5): ")

        S = [float(x) for x in s_input.split(",")]
        v = [float(x) for x in v_input.split(",")]

        if len(S) != len(v):
            print(" La cantidad de concentraciones y velocidades debe ser igual.")
        else:
            res = bio.ajustar_michaelis(S, v)
            print("\n Resultado del ajuste:")
            print(f"  Vmax = {res['Vmax']} ± {res['Vmax_error']}")
            print(f"  Km   = {res['Km']}   ± {res['Km_error']}")
            print(f"  R²   = {res['R2']}  (1.0 = ajuste perfecto)")
    except Exception as e:
        print(f"\n Error: {e}")

else:
    print("\n  Opción no válida. Ejecuta el script de nuevo.")

print("\n" + "=" * 50)