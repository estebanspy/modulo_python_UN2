# =============================================================================
# PROGRAMA 1 — Estructuras de selección (if, elif, else)
# Convierte una nota numérica (0-10) en su equivalente cualitativo.
# =============================================================================

# --- ENTRADA DE DATOS --------------------------------------------------------
print("=" * 50)
print("   CALIFICADOR DE NOTAS")
print("=" * 50)

# Se usa un bucle while para validar que la entrada sea correcta
entrada_valida = False
while not entrada_valida:
    try:
        nota = float(input("Introduce tu nota (0 - 10): "))
        if 0 <= nota <= 10:
            entrada_valida = True
        else:
            print("  ERROR: La nota debe estar entre 0 y 10.")
    except ValueError:
        print("  ERROR: Debes introducir un número.")

# --- SELECCIÓN ---------------------------------------------------------------
# if/elif/else evalúan la nota en orden descendente de rango.
# Solo se ejecuta el primer bloque cuya condición sea verdadera.
if nota >= 9:
    calificacion = "Sobresaliente"
elif nota >= 7:
    calificacion = "Notable"
elif nota >= 5:
    calificacion = "Aprobado"
else:
    calificacion = "Suspenso"

# --- SALIDA ------------------------------------------------------------------
print(f"\n  Nota: {nota} → {calificacion}")
print("=" * 50)
