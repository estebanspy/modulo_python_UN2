# =============================================================================
# PROGRAMA 2b — Bucle while: adivinar un número aleatorio entre 1 y 20
# El usuario tiene un máximo de 5 intentos.
# =============================================================================

import random  # Módulo estándar de Python para generar números aleatorios

# --- CONSTANTES --------------------------------------------------------------
LIMITE_INFERIOR = 1
LIMITE_SUPERIOR = 20
INTENTOS_MAXIMOS = 5

# --- INICIALIZACIÓN ----------------------------------------------------------
numero_secreto = random.randint(LIMITE_INFERIOR, LIMITE_SUPERIOR)
intentos_usados = 0
adivinado = False

# --- PRESENTACIÓN ------------------------------------------------------------
print("=" * 50)
print("   ADIVINA EL NÚMERO")
print("=" * 50)
print(f"  He pensado un número entre {LIMITE_INFERIOR} y {LIMITE_SUPERIOR}.")
print(f"  Tienes {INTENTOS_MAXIMOS} intentos.")
print("=" * 50)

# --- BUCLE WHILE -------------------------------------------------------------
# El bucle continúa mientras el usuario no haya adivinado
# y le queden intentos disponibles.
while intentos_usados < INTENTOS_MAXIMOS and not adivinado:
    intentos_restantes = INTENTOS_MAXIMOS - intentos_usados
    try:
        intento = int(input(f"\n  Intento {intentos_usados + 1}/{INTENTOS_MAXIMOS} → "))
    except ValueError:
        # Si el usuario escribe algo que no es número, se avisa sin gastar intento
        print("  Debes introducir un número entero.")
        continue  # Vuelve al inicio del bucle sin incrementar intentos

    intentos_usados += 1  # Solo se cuenta si la entrada fue válida

    # Pistas al usuario para orientar sus siguientes intentos
    if intento < numero_secreto:
        print("  Demasiado bajo. ⬆")
    elif intento > numero_secreto:
        print("  Demasiado alto. ⬇")
    else:
        adivinado = True  # Sale del bucle en la siguiente comprobación

# --- RESULTADO ---------------------------------------------------------------
print("\n" + "=" * 50)
if adivinado:
    print(f"  ¡Correcto! Adivinaste en {intentos_usados} intento(s). 🎉")
else:
    print(f"  Sin intentos. El número era: {numero_secreto}")
print("=" * 50)
