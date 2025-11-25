# p4_req_2_condicionales.py

# --- Requerimiento: Sentencias Condicionales (if, elif, else) ---

# 1. Variable de Entrada
# Asumimos que esta nota viene del cálculo del REQ 1 (7.0 es la nota máxima)
nota_final = 6.8 
certificado_nivel = ""
mensaje_distincion = ""

print("--- 🏆 CLASIFICADOR ABSOLUTO DE CERTIFICADOS ---")
print(f"Nota Final del Estudiante: {nota_final:.2f}")

# 2. Sentencia Condicional ABSOLUTA para la Clasificación
if nota_final >= 6.5:
    certificado_nivel = "Nivel Oro (Certificado de Excelencia)"
    
    # Condicional anidada para distinción especial
    if nota_final == 7.0:
        mensaje_distincion = "¡Distinción Categorica por Nota Perfecta!"
    elif nota_final >= 6.8:
        mensaje_distincion = "Mención Especial por Alto Rendimiento."
        
elif nota_final >= 5.0:
    certificado_nivel = "Nivel Plata (Certificado de Logro)"
    mensaje_distincion = "Felicitaciones por completar el curso."

elif nota_final >= 4.0:
    certificado_nivel = "Nivel Bronce (Certificado de Participación)"
    mensaje_distincion = "Recomendamos reforzar contenidos futuros."

else:
    certificado_nivel = "Sin Certificación (Nota Insuficiente)"
    mensaje_distincion = "Debe reprobar el módulo. No aplica para certificado."


# 3. Impresión del Resultado
print("\n-------------------------------------------")
print(f"Clasificación Categórica: {certificado_nivel}")
print(f"Mensaje de Distinción: {mensaje_distincion}")

# El script utiliza if/elif/else para determinar el flujo de decisión.