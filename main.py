import os
import tkinter as tk
from tkinter import messagebox

from logica.gestor import GestorEstudiantes
from gui.interfaz import AplicacionEstudiantes


BASE = os.path.dirname(os.path.abspath(__file__))
RUTA_JSON = os.path.join(BASE, "datos", "estudiantes.json")


def main():
    try:
        gestor = GestorEstudiantes(RUTA_JSON)
    except Exception as e:
        ventana = tk.Tk()
        ventana.withdraw()
        messagebox.showerror("Error", str(e))
        return

    app = AplicacionEstudiantes(gestor)
    app.mainloop()


main()