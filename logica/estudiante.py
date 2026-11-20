class Estudiante:
    def __init__(self, nombre, id_iest, carrera, semestre, correo):
        self.nombre = nombre
        self.id_iest = id_iest
        self.carrera = carrera
        self.semestre = semestre
        self.correo = correo

    # Convierte el estudiante a diccionario para guardarlo en el JSON
    def a_diccionario(self):
        diccionario = {
            "nombre": self.nombre,
            "id_iest": self.id_iest,
            "carrera": self.carrera,
            "semestre": self.semestre,
            "correo": self.correo
        }
        return diccionario