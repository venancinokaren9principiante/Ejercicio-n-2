#Creando la clase Padre (persona)
class persona():
    def __init__(self, nombre, apellido, genero, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.genero = genero
        self.edad = edad

#Creando la primera subclase o clase hije (paciente)
class paciente(persona):
    def __init__(self, nombre, apellido, genero, edad, emfermedad, tipo_sangre):
        super().__init__(nombre, apellido, genero, edad)
        self.emfermedad = emfermedad
        self.tipo_sangre = tipo_sangre

#Creando la segunda subclase o clase hije (doctor)
class doctor(persona):
    def __init__(self, nombre, apellido, genero, edad, especialialidad, hospital):
        super().__init__(nombre, apellido, genero, edad)
        self.especialidad = especialialidad
        self.hospital = hospital

#Creando Objetos
objeto1 = persona("Karen", "Venancino", "F", 22)
objeto2 = paciente("Maria", "Lana", "F", 35, "Tuberculosis", "O+")
objeto3 = doctor("Luis", "Carrasco", "M", 56, "Medicina General", "Hospital de Huaycan")

#Mostrar datos
print(objeto1.nombre)
print(objeto2.emfermedad)
print(objeto3.nombre)