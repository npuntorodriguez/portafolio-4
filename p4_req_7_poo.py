# p4_req_7_poo.py

# --- Requerimiento: Programación Orientada a Objetos (Clases) ---

# --- 1. Definición de la Clase Curso (Objeto Categórico) ---
class Curso:
    """Representa un curso o taller de la institución."""
    
    def __init__(self, codigo, nombre, precio):
        # Constructor
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio

    def mostrar_info(self):
        """Método que devuelve la información esencial del curso."""
        return f"Curso: {self.nombre} (Código: {self.codigo}) - Precio: ${self.precio} CLP"

# --- 2. Definición de la Clase Estudiante (Objeto Principal) ---
class Estudiante:
    """Representa un estudiante inscrito."""
    
    def __init__(self, nombre, edad, email, nombre_mama=""):
        # Constructor
        self.nombre = nombre
        self.edad = edad
        self.email = email
        self.nombre_mama = nombre_mama  # Relacionado con "English for Moms"
        self.cursos_inscritos = []      # Lista para guardar objetos Curso

    def inscribir_curso(self, curso_obj):
        """Método para inscribir al estudiante en un objeto Curso."""
        if isinstance(curso_obj, Curso):
            self.cursos_inscritos.append(curso_obj)
            print(f"🎉 ÉXITO: {self.nombre} ha sido inscrito/a en el curso: {curso_obj.nombre}.")
        else:
            # Lógica de validación dentro de la clase
            print("❌ ERROR: Solo se pueden inscribir objetos de la clase 'Curso'.")
    
    def mostrar_cursos_inscritos(self):
        """Método que lista los cursos inscritos y calcula el total."""
        print(f"\n--- CURSOS INSCRITOS DE: {self.nombre} ({self.nombre_mama}) ---")
        
        if not self.cursos_inscritos:
            print("  - ¡El estudiante no tiene cursos inscritos aún!")
        else:
            total_clp = 0
            for curso in self.cursos_inscritos:
                print(f"  - {curso.mostrar_info()}")
                total_clp += curso.precio
            print(f"\nTotal Categórico de Matrícula (Costo Base): ${total_clp} CLP")


# --- 3. DEMOSTRACIÓN DE POO ---

# Creación de Objetos Curso
curso_esp = Curso("KIDESP01", "Programa en Español", 35000)
curso_ing = Curso("KIDENG02", "Programa en Inglés", 25000)

# Creación de Objeto Estudiante
estudiante_hijo = Estudiante("Matías Pérez", 7, "matias@mail.com", nombre_mama="Naraly Ar")

# Uso de Métodos
estudiante_hijo.inscribir_curso(curso_esp)
estudiante_hijo.inscribir_curso(curso_ing)

# Mostrar el estado final
estudiante_hijo.mostrar_cursos_inscritos()