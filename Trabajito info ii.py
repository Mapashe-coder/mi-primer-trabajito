class Curso:

    def __init__(self, id_estudiante, duracion, codigo, nombre):
        self.id_estudiante = id_estudiante
        self.duracion = duracion
        self.codigo = codigo
        self.nombre = nombre

    def verificar_id(self):
        if self.id_estudiante > 0:
            return "Ingreso exitoso"
        else:
            return "el id debe ser mayor que 0"

    def verificar_duracion(self):
        if 20 < self.duracion < 60:
            return "Curso de duración media"
        elif self.duracion <= 20:
            return "Curso corto"
        else:
            return "Curso de larga duración"

    def mostrar_info(self):
        return "Curso: " + self.nombre + " | Código: " + self.codigo + " | Duración: " + str(self.duracion) + " horas"

    def modalidad(self):
        return "Curso presencial"



class CursoVirtual(Curso):

    def __init__(self, id_estudiante, duracion, codigo, nombre, plataforma):
        super().__init__(id_estudiante, duracion, codigo, nombre)
        self.plataforma = plataforma

    def modalidad(self):
        return "Curso virtual"

    def tipo_plataforma(self):
        if self.plataforma.lower() == "zoom":
            return "Curso virtual en tiempo real"
        else:
            return "Curso virtual con grabaciones"



def menu():
    while True:
        print("holi, bienvenido")
        print("1. Ingresar un Curso Presencial")
        print("2. Ingresar unCurso Virtual")
        print("3. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            id_est = int(input("Ingrese id del estudiante: "))
            duracion = int(input("Ingrese duración en horas: "))
            codigo = input("Ingrese código del curso: ")
            nombre = input("Ingrese nombre del curso: ")

            curso = Curso(id_est, duracion, codigo, nombre)

            print("Datos del curso")
            print(curso.verificar_id())
            print(curso.verificar_duracion())
            print(curso.mostrar_info())
            print(curso.modalidad())

        elif opcion == "2":
            id_est = int(input("Ingrese id del estudiante: "))
            duracion = int(input("Ingrese duración en horas: "))
            codigo = input("Ingrese código del curso: ")
            nombre = input("Ingrese nombre del curso: ")
            plataforma = input("Ingrese plataforma (Zoom u otra): ")

            curso_virtual = CursoVirtual(id_est, duracion, codigo, nombre, plataforma)

            print("Datos del curso")
            print(curso_virtual.verificar_id())
            print(curso_virtual.mostrar_info())
            print(curso_virtual.modalidad())
            print(curso_virtual.tipo_plataforma())

        elif opcion == "3":
            print("Hasta la proximaaa")
            break

        else:
            print("Opción inválida; Intente otra vez")


menu()