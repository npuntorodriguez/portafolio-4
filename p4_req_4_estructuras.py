# p4_req_4_estructuras.py

# --- Requerimiento: Estructuras de Datos (Listas y Diccionarios) ---

# 1. Definición de los Diccionarios (Objetos Curso)
# Cada diccionario representa un curso con sus atributos clave.

# --- CURSOS CATEGÓRICOS PARA NIÑOS (KIDS) - Todos Online En Vivo ---
curso_esp = {
    "codigo": "KIDESP01",
    "nombre": "Programa en Español (Currículo Base)",
    "publico": "Niños (6-10 años)",
    "modalidad": "Online En Vivo", # <--- CRÍTICO
    "precio": 35000,
    "inscripcion_abierta": True 
}

curso_ing = {
    "codigo": "KIDENG02",
    "nombre": "Programa en Inglés (Immersion)",
    "publico": "Niños (8-12 años)",
    "modalidad": "Online En Vivo", # <--- CRÍTICO
    "precio": 25000,
    "inscripcion_abierta": False # Cerrado
}

curso_creacion = {
    "codigo": "KIDCRE03",
    "nombre": "Taller 'La Creación' (Estudio Bíblico)",
    "publico": "Niños (6-13 años)",
    "modalidad": "Online En Vivo",
    "precio": 18000,
    "inscripcion_abierta": True 
}

curso_anatomia = {
    "codigo": "KIDANA04",
    "nombre": "Taller 'Tú Anatomía Creación de Dios'",
    "publico": "Niños (9-13 años)",
    "modalidad": "Online En Vivo",
    "precio": 22000,
    "inscripcion_abierta": True 
}

# --- CURSOS CATEGÓRICOS PARA MAMÁS (MOMS) ---
curso_moms_english = {
    "codigo": "MOMEN201",
    "nombre": "Taller English for Moms",
    "publico": "Adultos (Mamás)",
    "modalidad": "Online En Vivo",
    "precio": 12000,
    "inscripcion_abierta": True 
}

curso_teologia = {
    "codigo": "MOMTE202",
    "nombre": "Taller de Teología",
    "publico": "Adultos (Mamás)",
    "modalidad": "Grabado", # <--- ÚNICO GRABADO (REQUERIMIENTO ABSOLUTO)
    "precio": 15000,
    "inscripcion_abierta": False # Cerrado
}


# 2. Lista ABSOLUTA (Estructura Principal)
# La Lista contiene todos los Diccionarios de los cursos.
catalogo_cursos = [
    curso_esp,
    curso_ing,
    curso_creacion,
    curso_anatomia,
    curso_moms_english,
    curso_teologia
]


# 3. Uso de Sentencia Iterativa para mostrar el Catálogo
print("\n--- 📚 CATÁLOGO ABSOLUTO DE CURSOS (ESTRUCTURAS DE DATOS) ---")
print(f"Total de Cursos en Catálogo: {len(catalogo_cursos)}\n")

for curso in catalogo_cursos:
    # Accediendo a los valores dentro de cada Diccionario
    estado = "ABIERTA" if curso["inscripcion_abierta"] else "CERRADA"
    
    print("--------------------------------------------------")
    print(f"[{curso['codigo']}] {curso['nombre']}")
    print(f"  Público: {curso['publico']}")
    print(f"  Modalidad: {curso['modalidad']}")
    print(f"  Precio: ${curso['precio']} CLP")
    print(f"  Inscripción: {estado}")
    
# El script demuestra el uso CRÍTICO y ABSOLUTO de Listas y Diccionarios.