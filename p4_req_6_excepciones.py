# p4_req_6_excepciones.py

# --- Requerimiento: Manejo de Excepciones (try y except) ---

def calcular_cuota_segura():
    """
    Función que solicita al usuario el monto total y el número de cuotas,
    utilizando try/except para manejar errores de entrada (ValueError) y 
    errores matemáticos (ZeroDivisionError).
    """
    print("\n--- 🛡️ CÁLCULO DE CUOTA SEGURO PARA MATRÍCULA ---")
    
    # Valores de ejemplo para la simulación
    monto_total = 50000 

    # Bloque TRY/EXCEPT para manejar la entrada de datos
    try:
        # Solicitud Categórica de la entrada del usuario
        num_cuotas_str = input(f"Ingrese el número de cuotas para el monto de ${monto_total} CLP (debe ser un número entero): ")
        
        # Conversión que puede fallar (ValueError)
        num_cuotas = int(num_cuotas_str) 

        # Si la conversión fue exitosa, procedemos al cálculo
        # Esto puede causar un ZeroDivisionError si num_cuotas es 0
        if num_cuotas <= 0:
            # Lanzamos una excepción para forzar el manejo controlado
            raise ZeroDivisionError("El número de cuotas debe ser mayor a cero.")
            
        monto_cuota = monto_total / num_cuotas
        
        print(f"\n✅ ÉXITO: Monto total: ${monto_total} CLP")
        print(f"Dividido en: {num_cuotas} cuotas")
        print(f"Monto de cada cuota ABSOLUTA: ${monto_cuota:.2f} CLP")

    # Captura 1: Si la conversión a int falla (ej: ingresa 'abc')
    except ValueError:
        print("\n❌ ERROR CRÍTICO: Debe ingresar un número válido (ej: 3, 5).")
        print("El sistema no puede procesar letras o símbolos.")

    # Captura 2: Si num_cuotas es 0 o forzamos el error con raise
    except ZeroDivisionError as e:
        print(f"\n❌ ERROR CRÍTICO: {e}")
        print("La cuota debe ser 1 (pago único) o más para calcular la división.")
    
    # Bloque finally: Siempre se ejecuta
    finally:
        print("\n--- Proceso de facturación con gestión de errores terminado. ---")


# Ejecución de la función (el sistema ahora es robusto)
calcular_cuota_segura()