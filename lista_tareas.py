# ---------------------------------------------------------
# APLICACIÓN GUI: LISTA DE TAREAS
# Autor: (tu nombre)
# Descripción:
# Aplicación para añadir, completar y eliminar tareas
# utilizando Tkinter y manejo de eventos.
# ---------------------------------------------------------

import tkinter as tk
from tkinter import messagebox


# ---------------------------------------------------------
# CLASE PRINCIPAL DE LA APLICACIÓN
# ---------------------------------------------------------
class ListaTareasApp:
    def __init__(self, root):
        # Configuración de la ventana principal
        self.root = root
        self.root.title("Lista de Tareas")
        self.root.geometry("400x400")

        # Lista donde se guardan las tareas
        self.tareas = []

        # -----------------------------
        # CAMPO DE ENTRADA DE TEXTO
        # -----------------------------
        self.entrada_tarea = tk.Entry(root, width=40)
        self.entrada_tarea.pack(pady=10)

        # Evento: presionar Enter para añadir tarea
        self.entrada_tarea.bind("<Return>", self.agregar_tarea_evento)

        # -----------------------------
        # BOTONES
        # -----------------------------
        self.boton_agregar = tk.Button(
            root,
            text="Añadir Tarea",
            command=self.agregar_tarea
        )
        self.boton_agregar.pack(pady=5)

        self.boton_completar = tk.Button(
            root,
            text="Marcar como Completada",
            command=self.marcar_completada
        )
        self.boton_completar.pack(pady=5)

        self.boton_eliminar = tk.Button(
            root,
            text="Eliminar Tarea",
            command=self.eliminar_tarea
        )
        self.boton_eliminar.pack(pady=5)

        # -----------------------------
        # LISTBOX PARA MOSTRAR TAREAS
        # -----------------------------
        self.lista = tk.Listbox(root, width=50, height=10)
        self.lista.pack(pady=10)

        # Evento opcional: doble clic para completar tarea
        self.lista.bind("<Double-Button-1>", self.marcar_completada_evento)

    # -----------------------------------------------------
    # FUNCIONES DE LA APLICACIÓN
    # -----------------------------------------------------

    # Añadir tarea desde botón
    def agregar_tarea(self):
        tarea = self.entrada_tarea.get()

        if tarea == "":
            messagebox.showwarning("Advertencia", "Escribe una tarea")
            return

        self.tareas.append({"texto": tarea, "completada": False})
        self.actualizar_lista()
        self.entrada_tarea.delete(0, tk.END)

    # Añadir tarea presionando Enter
    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    # Marcar tarea como completada
    def marcar_completada(self):
        seleccion = self.lista.curselection()

        if not seleccion:
            messagebox.showwarning("Advertencia", "Selecciona una tarea")
            return

        indice = seleccion[0]
        self.tareas[indice]["completada"] = True
        self.actualizar_lista()

    # Evento de doble clic
    def marcar_completada_evento(self, event):
        self.marcar_completada()

    # Eliminar tarea
    def eliminar_tarea(self):
        seleccion = self.lista.curselection()

        if not seleccion:
            messagebox.showwarning("Advertencia", "Selecciona una tarea")
            return

        indice = seleccion[0]
        del self.tareas[indice]
        self.actualizar_lista()

    # Actualiza la lista visual
    def actualizar_lista(self):
        self.lista.delete(0, tk.END)

        for tarea in self.tareas:
            texto = tarea["texto"]

            if tarea["completada"]:
                texto = "✔ " + texto

            self.lista.insert(tk.END, texto)


# ---------------------------------------------------------
# EJECUCIÓN DEL PROGRAMA
# ---------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ListaTareasApp(root)
    root.mainloop()