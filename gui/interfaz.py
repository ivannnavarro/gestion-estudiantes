import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from logica.estudiante import Estudiante

CARRERAS = [
    "Ingeniería en Mecatrónica",
    "Ingeniería en Sistemas Computacionales",
    "Ingeniería Industrial",
    "Ingeniería Quimica",
    "Administración",
    "Medicina",
    "Otra"
]


class AplicacionEstudiantes(tk.Tk):
    def __init__(self, gestor):
        super().__init__()
        self.gestor = gestor
        self.title("Gestión de Estudiantes")
        self.resizable(False, False)
        self.crear_widgets()

    def crear_widgets(self):
        marco = ttk.Frame(self, padding=20)
        marco.grid(row=0, column=0)

        titulo = ttk.Label(marco, text="Gestión de Estudiantes",
                           font=("Arial", 16, "bold"))
        titulo.grid(row=0, column=0, columnspan=2, pady=10)

        # Variables donde se guardan los datos escritos
        self.var_nombre = tk.StringVar()
        self.var_id = tk.StringVar()
        self.var_carrera = tk.StringVar()
        self.var_semestre = tk.StringVar()
        self.var_correo = tk.StringVar()

        # Nombre
        ttk.Label(marco, text="Nombre:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.entry_nombre = ttk.Entry(marco, textvariable=self.var_nombre, width=35)
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)

        # ID IEST
        ttk.Label(marco, text="ID IEST:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.entry_id = ttk.Entry(marco, textvariable=self.var_id, width=35)
        self.entry_id.grid(row=2, column=1, padx=5, pady=5)

        # Carrera
        ttk.Label(marco, text="Carrera:").grid(row=3, column=0, sticky="e", padx=5, pady=5)
        combo_carrera = ttk.Combobox(marco, textvariable=self.var_carrera,
                                     values=CARRERAS, width=33)
        combo_carrera.grid(row=3, column=1, padx=5, pady=5)

        # Semestre
        semestres = []
        for i in range(1, 13):
            semestres.append(str(i))
        ttk.Label(marco, text="Semestre:").grid(row=4, column=0, sticky="e", padx=5, pady=5)
        combo_semestre = ttk.Combobox(marco, textvariable=self.var_semestre,
                                      values=semestres, width=33, state="readonly")
        combo_semestre.grid(row=4, column=1, padx=5, pady=5)

        # Correo
        ttk.Label(marco, text="Correo:").grid(row=5, column=0, sticky="e", padx=5, pady=5)
        self.entry_correo = ttk.Entry(marco, textvariable=self.var_correo, width=35)
        self.entry_correo.grid(row=5, column=1, padx=5, pady=5)

        # Botones
        botones = ttk.Frame(marco)
        botones.grid(row=6, column=0, columnspan=2, pady=15)

        ttk.Button(botones, text="Guardar", command=self.guardar, width=10).grid(row=0, column=0, padx=3)
        ttk.Button(botones, text="Buscar", command=self.buscar, width=10).grid(row=0, column=1, padx=3)
        ttk.Button(botones, text="Eliminar", command=self.eliminar, width=10).grid(row=0, column=2, padx=3)
        ttk.Button(botones, text="Imprimir", command=self.imprimir, width=10).grid(row=0, column=3, padx=3)
        ttk.Button(botones, text="Limpiar", command=self.limpiar, width=10).grid(row=0, column=4, padx=3)

    # ---------- Funciones de apoyo ----------
    def leer_formulario(self):
        est = Estudiante(
            self.var_nombre.get().strip(),
            self.var_id.get().strip(),
            self.var_carrera.get().strip(),
            self.var_semestre.get().strip(),
            self.var_correo.get().strip()
        )
        return est

    def mostrar_estudiante(self, est):
        self.var_nombre.set(est.nombre)
        self.var_id.set(est.id_iest)
        self.var_carrera.set(est.carrera)
        self.var_semestre.set(est.semestre)
        self.var_correo.set(est.correo)

    def limpiar(self):
        self.var_nombre.set("")
        self.var_id.set("")
        self.var_carrera.set("")
        self.var_semestre.set("")
        self.var_correo.set("")
        self.entry_nombre.focus()


    def id_valido(self):
        id_texto = self.var_id.get().strip()

        if id_texto == "":
            messagebox.showwarning("ID vacío", "Escribe el ID IEST.")
            self.entry_id.focus()
            return False

        if not id_texto.isdigit():
            messagebox.showerror("ID inválido",
                                 "El ID IEST solo puede contener números.\n"
                                 "Vuelve a ingresarlo.")
            self.var_id.set("")
            self.entry_id.focus()
            return False

        return True

    # ---------- Botones ----------
    def guardar(self):
        # Primero se revisa el ID
        if not self.id_valido():
            return

        est = self.leer_formulario()

        error = self.gestor.validar(est)
        if error != "":
            messagebox.showwarning("Datos inválidos", error)
            return

        try:
            if self.gestor.buscar(est.id_iest) is not None:
                respuesta = messagebox.askyesno("ID existente",
                                                "Ya existe el ID " + est.id_iest +
                                                ".\n¿Deseas actualizar sus datos?")
                if respuesta:
                    self.gestor.actualizar(est)
                    messagebox.showinfo("Éxito", "Estudiante actualizado correctamente.")
                    self.limpiar()
            else:
                self.gestor.crear(est)
                messagebox.showinfo("Éxito", "Estudiante guardado correctamente.")
                self.limpiar()
        except Exception as e:
            messagebox.showerror("Error de archivo", str(e))

    def buscar(self):
        if not self.id_valido():
            return

        est = self.gestor.buscar(self.var_id.get().strip())
        if est is None:
            messagebox.showwarning("Búsqueda", "No hay un estudiante con ese ID.")
        else:
            self.mostrar_estudiante(est)

    def eliminar(self):
        if not self.id_valido():
            return

        est = self.gestor.buscar(self.var_id.get().strip())
        if est is None:
            messagebox.showwarning("Eliminar", "No hay un estudiante con ese ID.")
            return

        respuesta = messagebox.askyesno("Confirmar eliminación",
                                        "¿Eliminar a " + est.nombre + " (ID " + est.id_iest + ")?")
        if respuesta:
            try:
                self.gestor.eliminar(est.id_iest)
                messagebox.showinfo("Éxito", "Estudiante eliminado correctamente.")
                self.limpiar()
            except Exception as e:
                messagebox.showerror("Error de archivo", str(e))

    def imprimir(self):
        if len(self.gestor.estudiantes) == 0:
            messagebox.showwarning("Imprimir", "No hay estudiantes registrados.")
            return

        ruta = filedialog.asksaveasfilename(title="Guardar listado",
                                            defaultextension=".txt",
                                            initialfile="estudiantes.txt",
                                            filetypes=[("Archivo de texto", "*.txt")])
        if ruta == "":
            return

        try:
            self.gestor.imprimir_en_archivo(ruta)
            messagebox.showinfo("Éxito", "Listado guardado en:\n" + ruta)
        except Exception as e:
            messagebox.showerror("Error de archivo", str(e))