# p4_req_3_iterativas.py

# --- Requerimiento: Sentencias Iterativas (for y while) ---

# 1. Simulación de Progreso Semanal (Bucle FOR)
total_semanas = 6
print("--- 🗓️ SEGUIMIENTO ABSOLUTO DE MÓDULOS SEMANALES ---")

# Bucle FOR: Se usa cuando se conoce el número de iteraciones (6 semanas)
for semana in range(1, total_semanas + 1):
    if semana % 2 == 0:
        # Uso de operador módulo para acción en semanas pares
        print(f"Semana {semana}: Módulo CRÍTICO completado. (¡Felicidades!)")
    else:
        print(f"Semana {semana}: Módulo en progreso.")


# 2. Simulación de Intentos de Tarea (Bucle WHILE)
max_intentos = 3
intentos_actuales = 0
tarea_aprobada = False

print("\n--- 📝 VERIFICACIÓN ABSOLUTA DE INTENTOS DE TAREA ---")

# Bucle WHILE: Se usa cuando no se conoce el número de iteraciones exacto, 
# sino que depende de una condición (aprobación o límite de intentos)
while intentos_actuales < max_intentos and not tarea_aprobada:
    intentos_actuales += 1
    print(f"Intento Nº {intentos_actuales} de {max_intentos}...")
    
    # Simulación de la lógica de aprobación (cambia la condición de salida)
    if intentos_actuales == max_intentos:
        tarea_aprobada = True # La aprueba en el último intento
        print("\n🎉 ÉXITO CATEGÓRICO: Tarea aprobada just-in-time.")
    elif intentos_actuales < max_intentos:
        print("  - Tarea no aprobada. Hay retroalimentación disponible.")
    
# Condicional final para mostrar el resultado
if intentos_actuales >= max_intentos and not tarea_aprobada:
    print("\n🚫 ALERTA: Se ha excedido el máximo de 3 intentos. Debe contactar a soporte.")

# El script demuestra el uso ABSOLUTO de for y while.