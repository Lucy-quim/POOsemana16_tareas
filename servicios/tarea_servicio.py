from modelos.tarea import Tarea

class TareaServicio:
    def __init__(self):
        self.tareas = []

    def añadir_tarea(self, descripcion):
        if descripcion.strip():
            nueva_tarea = Tarea(descripcion)
            self.tareas.append(nueva_tarea)
            return nueva_tarea
        return None

    def eliminar_tarea(self, indice):
        if 0 <= indice < len(self.tareas):
            return self.tareas.pop(indice)
        return None

    def completar_tarea(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas[indice].marcar_completada()
            return True
        return False

    def obtener_todas(self):
        return self.tareas
