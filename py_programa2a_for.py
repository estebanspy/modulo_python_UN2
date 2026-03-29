# =============================================================================
# PROGRAMA 2a — Bucle for: suma de números pares entre 1 y 100
# =============================================================================

# --- INICIALIZACIÓN ----------------------------------------------------------
suma_pares = 0  # Acumulador — se irá sumando en cada iteración

# --- BUCLE FOR ---------------------------------------------------------------
# range(2, 101, 2) genera los números pares: 2, 4, 6, ..., 100
# Argumento 1: inicio (2), Argumento 2: fin exclusivo (101), Argumento 3: paso (2)
for numero in range(2, 101, 2):
    suma_pares += numero  # Equivale a: suma_pares = suma_pares + numero

# --- SALIDA ------------------------------------------------------------------
print("=" * 50)
print("   SUMA DE NÚMEROS PARES (1-100)")
print("=" * 50)
print(f"  Resultado: {suma_pares}")
print("=" * 50)
# La suma de los pares del 1 al 100 es 2550 (verificación matemática)
