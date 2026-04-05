import tkinter as tk
from servicios.tarea_servicio import TareaServicio
from ui.app_tkinter import TodoApp

if __name__ == "__main__":
    root = tk.Tk()
    servicio = TareaServicio()
    app = TodoApp(root, servicio)
    root.mainloop()
