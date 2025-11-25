# p4_req_5_funciones.py

# --- Requerimiento: Funciones para Reutilización (def) ---

def calcular_paquete_biprograma(precio_esp, precio_ing, descuento_paquete):
    """
    Calcula el costo final de una matrícula aplicando un descuento fijo 
    si el estudiante toma ambos programas (Paquete Biprograma).
    
    Args:
        precio_esp (int): Costo base del Programa en Español.
        precio_ing (int): Costo base del Programa en Inglés.
        descuento_paquete (int): El monto fijo de descuento al tomar el paquete.
        
    Returns:
        tuple: (precio_individual_total, precio_paquete_final)
    """
    # 1. Suma ABSOLUTA de los precios individuales
    precio_individual_total = precio_esp + precio_ing
    
    # 2. Aplicación del descuento fijo
    precio_paquete_final = precio_individual_total - descuento_paquete
    
    # La función devuelve dos valores (reutilización del resultado)
    return precio_individual_total, precio_paquete_final


# 1. Variables de Entrada (Valores en Pesos Chilenos - CLP)
PRECIO_ESPANOL = 35000 
PRECIO_INGLES = 25000
DESCUENTO_PAQUETE = 10000 # Descuento fijo por tomar ambos programas

# 2. Escenario 1: Uso de la Función para calcular el Paquete Biprograma (Niños)
# La función se llama y se reutiliza la lógica interna
costo_individual_total, costo_final_paquete = calcular_paquete_biprograma(
    PRECIO_ESPANOL, 
    PRECIO_INGLES, 
    DESCUENTO_PAQUETE
)

print("--- 💸 CÁLCULO DE MATRÍCULA CATEGÓRICO CON FUNCIÓN ---")
print(f"Cursos Individuales: Español (${PRECIO_ESPANOL}) + Inglés (${PRECIO_INGLES})")
print(f"Suma Individual ABSOLUTA (Sin Descuento): ${costo_individual_total} CLP")
print(f"Descuento Fijo por Paquete Aplicado: ${DESCUENTO_PAQUETE} CLP")
print(f"COSTO FINAL del Paquete (Función Reutilizada): ${costo_final_paquete} CLP")


# 3. Escenario 2: Reutilización de la Función para otros Cursos (Talleres de Mamás)
# Reutilización total de la misma función con nuevos parámetros
precio_taller_a = 15000
precio_taller_b = 12000
descuento_moms = 5000

total_moms_individual, total_moms_paquete = calcular_paquete_biprograma(
    precio_taller_a,
    precio_taller_b,
    descuento_moms
)

print("\n--------------------------------------------------------")
print("Cálculo del Paquete de Talleres para Mamás (Teología + English):")
print(f"Suma Individual de Talleres: ${total_moms_individual} CLP")
print(f"Descuento Fijo: ${descuento_moms} CLP")
print(f"COSTO FINAL del Paquete de Mamás (Función Reutilizada): ${total_moms_paquete} CLP")