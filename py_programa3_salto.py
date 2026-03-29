# =============================================================================
# PROGRAMA 3 — Estructuras de salto: break, continue, pass
# Recorre los números del 1 al 10:
#   - Omite el 5 con continue
#   - Detiene el bucle en el 8 con break
#   - Usa pass como marcador de posición para el número 3
# =============================================================================

print("=" * 50)
print("   ESTRUCTURAS DE SALTO")
print("=" * 50)
print("  Recorriendo números del 1 al 10:\n")

for numero in range(1, 11):

    # BREAK: detiene completamente el bucle cuando numero == 8
    if numero == 8:
        print(f"  {numero} → BREAK: bucle detenido aquí.")
        break  # No se ejecuta ninguna iteración más

    # CONTINUE: salta la iteración actual cuando numero == 5
    # No imprime el 5 ni ejecuta el código que hay debajo
    if numero == 5:
        print(f"  {numero} → CONTINUE: número omitido.")
        continue  # Vuelve directamente al siguiente valor del for

    # PASS: marcador de posición — no hace nada pero es sintácticamente válido.
    # Útil durante el desarrollo para dejar un bloque vacío temporalmente.
    if numero == 3:
        pass  # En una versión futura aquí se añadiría lógica especial

    # Esta línea solo se ejecuta si no se ha disparado break ni continue
    print(f"  {numero} → impreso correctamente.")

print("=" * 50)
print("  Fin del programa.")
print("=" * 50)
