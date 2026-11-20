import json
import os
from datetime import datetime

from logica.estudiante import Estudiante


class GestorEstudiantes:
    def __init__(self, ruta_json):
        self.ruta_json = ruta_json
        self.estudiantes = []  # lista de objetos Estudiante
        self.cargar()

    # ---------- Archivo JSON ----------
    def cargar(self):
        # Si el archivo no existe, se crea vacío
        if not os.path.exists(self.ruta_json):
            carpeta = os.path.dirname(self.ruta_json)
            os.makedirs(carpeta, exist_ok=True)
            self.guardar_archivo()
            return

        try:
            with open(self.ruta_json, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
            for d in datos:
                est = Estudiante(d["nombre"], d["id_iest"], d["carrera"],
                                 str(d["semestre"]), d["correo"])
                self.estudiantes.append(est)
        except Exception as error:
            raise Exception("No se pudo leer el archivo: " + str(error))

    def guardar_archivo(self):
        datos = []
        for est in self.estudiantes:
            datos.append(est.a_diccionario())
        try:
            with open(self.ruta_json, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, indent=4, ensure_ascii=False)
        except Exception as error:
            raise Exception("No se pudo guardar el archivo: " + str(error))

    # ---------- Validaciones ----------
    # Regresa un texto con el error, o "" si todo está bien
    def validar(self, est):
        if est.nombre == "":
            return "El nombre es obligatorio."
        if est.id_iest == "":
            return "El ID IEST es obligatorio."
        if not est.id_iest.isdigit():
            return "El ID IEST solo puede contener números."
        if est.carrera == "":
            return "La carrera es obligatoria."
        if est.semestre == "":
            return "El semestre es obligatorio."
        if est.correo == "":
            return "El correo es obligatorio."
        if "@" not in est.correo or "." not in est.correo:
            return "El correo no es válido."
        return ""

    # ---------- CRUD ----------
    def buscar(self, id_iest):
        for est in self.estudiantes:
            if est.id_iest == id_iest:
                return est
        return None  # no se encontró

    def crear(self, est):
        self.estudiantes.append(est)
        self.guardar_archivo()

    def actualizar(self, est):
        for i in range(len(self.estudiantes)):
            if self.estudiantes[i].id_iest == est.id_iest:
                self.estudiantes[i] = est
        self.guardar_archivo()

    def eliminar(self, id_iest):
        est = self.buscar(id_iest)
        if est is not None:
            self.estudiantes.remove(est)
            self.guardar_archivo()

    # ---------- Imprimir ----------
    def imprimir_en_archivo(self, ruta_txt):
        try:
            with open(ruta_txt, "w", encoding="utf-8") as archivo:
                archivo.write("LISTADO DE ESTUDIANTES\n")
                archivo.write("Generado: " + datetime.now().strftime("%d/%m/%Y %H:%M") + "\n")
                archivo.write("Total: " + str(len(self.estudiantes)) + "\n")
                archivo.write("=" * 50 + "\n")
                contador = 1
                for est in self.estudiantes:
                    archivo.write("Estudiante " + str(contador) + "\n")
                    archivo.write("  Nombre   : " + est.nombre + "\n")
                    archivo.write("  ID IEST  : " + est.id_iest + "\n")
                    archivo.write("  Carrera  : " + est.carrera + "\n")
                    archivo.write("  Semestre : " + est.semestre + "\n")
                    archivo.write("  Correo   : " + est.correo + "\n")
                    archivo.write("-" * 50 + "\n")
                    contador = contador + 1
        except Exception as error:
            raise Exception("No se pudo escribir el archivo: " + str(error))
