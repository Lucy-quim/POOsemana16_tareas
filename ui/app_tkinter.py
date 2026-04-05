import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio
        self.root.title("Gestor de Tareas")
        
        # --- Componentes UI ---
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)
        self.entry.focus_set() # Foco inicial

        self.btn_add = tk.Button(root, text="Añadir (Enter)", command=self.add_task)
        self.btn_add.pack()

        self.listbox = tk.Listbox(root, width=50, height=10)
        self.listbox.pack(pady=10)

        self.btn_complete = tk.Button(root, text="Completar (C)", command=self.complete_task)
        self.btn_complete.pack(side=tk.LEFT, padx=20)

        self.btn_delete = tk.Button(root, text="Eliminar (Del/D)", command=self.delete_task)
        self.btn_delete.pack(side=tk.RIGHT, padx=20)

        # --- Atajos de Teclado (Bindings) ---
        self.root.bind('<Return>', lambda e: self.add_task())
        self.root.bind('<c>', lambda e: self.complete_task())
        self.root.bind('<C>', lambda e: self.complete_task())
        self.root.bind('<Delete>', lambda e: self.delete_task())
        self.root.bind('<d>', lambda e: self.delete_task())
        self.root.bind('<Escape>', lambda e: self.root.destroy())

    def update_list(self):
        self.listbox.delete(0, tk.END)
        for tarea in self.servicio.obtener_todas():
            item = str(tarea)
            self.listbox.insert(tk.END, item)
            if tarea.completada:
                self.listbox.itemconfig(tk.END, fg="gray") # Feedback visual

    def add_task(self):
        desc = self.entry.get()
        if self.servicio.añadir_tarea(desc):
            self.entry.delete(0, tk.END)
            self.update_list()
        else:
            messagebox.showwarning("Error", "La tarea no puede estar vacía")

    def complete_task(self):
        try:
            index = self.listbox.curselection()[0]
            self.servicio.completar_tarea(index)
            self.update_list()
        except IndexError:
            messagebox.showwarning("Aviso", "Selecciona una tarea primero")

    def delete_task(self):
        try:
            index = self.listbox.curselection()[0]
            self.servicio.eliminar_tarea(index)
            self.update_list()
        except IndexError:
            messagebox.showwarning("Aviso", "Selecciona una tarea para eliminar")

