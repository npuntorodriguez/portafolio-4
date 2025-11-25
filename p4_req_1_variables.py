# p4_req_1_variables.py

# --- Requerimiento: Variables, Operadores y Tipos de Datos ---

# 1. Variables de Entrada (Tipos de Datos)
nombre_estudiante = "Sofía Martínez" # Tipo: String (Cadena de texto)
curso_inscrito = "Taller 'Música en colores'" # Tipo: String
nota_tarea_1 = 6.5                  # Tipo: Float (Flotante)
nota_evaluacion_final = 5.8         # Tipo: Float
ponderacion_tarea = 0.40            # Tipo: Float (40%)
ponderacion_final = 0.60            # Tipo: Float (60%)
max_intentos_excedidos = False      # Tipo: Boolean (Booleano)
costo_clp = 15000                   # Tipo: Int (Entero)


# 2. Operación Categórica (Cálculo Ponderado)
# Uso de Operadores aritméticos (* y +)
nota_final_ponderada = (nota_tarea_1 * ponderacion_tarea) + (nota_evaluacion_final * ponderacion_final)

# Uso de Operador lógico (not)
inscripcion_activa = not max_intentos_excedidos 


# 3. Impresión de Resultados
print("--- 🔢 CÁLCULO ABSOLUTO DE NOTAS Y REGISTRO ---")
print(f"Estudiante: {nombre_estudiante}")
print(f"Curso: {curso_inscrito}")
print("-----------------------------------------")
print(f"Nota Tarea (40%): {nota_tarea_1:.2f}")
print(f"Nota Evaluación Final (60%): {nota_evaluacion_final:.2f}")
print(f"NOTA FINAL PONDERADA: {nota_final_ponderada:.2f}")
print(f"\nEstado de Inscripción Activa: {inscripcion_activa} (Tipo: {type(inscripcion_activa)})")
print(f"Costo del Curso (Tipo: {type(costo_clp)}): ${costo_clp} CLP")

# Este script demuestra el uso CRÍTICO de varios tipos de datos y operadores.