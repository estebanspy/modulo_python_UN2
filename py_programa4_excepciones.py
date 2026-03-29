# =============================================================================
# PROGRAMA 4 — Control de excepciones: try, except, else, finally
# Solicita dos números e intenta dividirlos.
# Controla: entradas no numéricas y división por cero.
# =============================================================================

print("=" * 50)
print("   CALCULADORA DE DIVISIÓN")
print("=" * 50)

# --- ENTRADA Y CONTROL DE EXCEPCIONES ----------------------------------------
# El bloque try-except gestiona dos tipos de error:
#   1. ValueError   → el usuario escribe algo que no es número
#   2. ZeroDivisionError → el divisor es 0

try:
    # Intentamos leer y convertir los dos números
    dividendo = float(input("  Introduce el dividendo: "))
    divisor = float(input("  Introduce el divisor:   "))

    # Si llegamos aquí, ambas conversiones fueron correctas
    resultado = dividendo / divisor

except ValueError:
    # Se lanza automáticamente cuando float() recibe texto no numérico
    print("\n  ERROR: Solo se permiten números. Introduce valores válidos.")

except ZeroDivisionError:
    # Se lanza automáticamente cuando se intenta dividir entre 0
    print("\n  ERROR: No se puede dividir entre cero.")

else:
    # El bloque else solo se ejecuta si NO hubo ninguna excepción
    print(f"\n  {dividendo} ÷ {divisor} = {resultado:.4f}")

finally:
    # El bloque finally SIEMPRE se ejecuta, haya o no excepción.
    # Ideal para cerrar recursos, limpiar o mostrar un mensaje de cierre.
    print("\n" + "=" * 50)
    print("  Programa finalizado.")
    print("=" * 50)
