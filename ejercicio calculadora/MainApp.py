import tkinter as tk
from tkinter import ttk, messagebox
from algoritmos import CuadradosMedios, ProductosMedios, MultiplicadorConstante
from pruebas import PruebaMedias, PruebaVarianza, PruebaUniformidad

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Algoritmos de Números Aleatorios")
        self.root.geometry("800x400")
        self.root.configure(bg="#FFFFFF")  # Set root background to white
        self.lista_r = []

        # Frame para la barra lateral izquierda (menú)
        self.menu_frame = tk.Frame(self.root, width=200, bg="#1E3A8A")  # Dark blue sidebar
        self.menu_frame.pack(side=tk.LEFT, fill=tk.Y)

        # Frame para el contenido central
        self.contenido_frame = tk.Frame(self.root, bg="#FFFFFF")  # White content area
        self.contenido_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Frame para el panel derecho (pruebas)
        self.pruebas_frame = tk.Frame(self.root, width=150, bg="#1E3A8A")  # Dark blue right panel
        self.pruebas_frame.pack(side=tk.RIGHT, fill=tk.Y)

        # Título en la barra lateral izquierda
        tk.Label(self.menu_frame, text="Algoritmos:", font=("Arial", 12, "bold"), bg="#1E3A8A", fg="#FFFFFF").pack(pady=10)

        # Botones de algoritmos
        tk.Button(self.menu_frame, text="Cuadrados Medios", command=self.mostrar_cuadrados_medios, bg="#60A5FA", fg="#FFFFFF", font=("Arial", 10)).pack(pady=5, padx=10, fill=tk.X)
        tk.Button(self.menu_frame, text="Productos Medios", command=self.mostrar_productos_medios, bg="#60A5FA", fg="#FFFFFF", font=("Arial", 10)).pack(pady=5, padx=10, fill=tk.X)
        tk.Button(self.menu_frame, text="Multiplicador Constante", command=self.mostrar_multiplicador_constante, bg="#60A5FA", fg="#FFFFFF", font=("Arial", 10)).pack(pady=5, padx=10, fill=tk.X)

        # Título en el panel derecho
        tk.Label(self.pruebas_frame, text="Pruebas Estadísticas:", font=("Arial", 12, "bold"), bg="#1E3A8A", fg="#FFFFFF").pack(pady=10)

        # Botones de pruebas
        tk.Button(self.pruebas_frame, text="Prueba de Medias", command=self.abrir_prueba_medias, bg="#60A5FA", fg="#FFFFFF", font=("Arial", 10)).pack(pady=5, padx=10, fill=tk.X)
        tk.Button(self.pruebas_frame, text="Prueba de Varianza", command=self.abrir_prueba_varianza, bg="#60A5FA", fg="#FFFFFF", font=("Arial", 10)).pack(pady=5, padx=10, fill=tk.X)
        tk.Button(self.pruebas_frame, text="Prueba de Uniformidad", command=self.abrir_prueba_uniformidad, bg="#60A5FA", fg="#FFFFFF", font=("Arial", 10)).pack(pady=5, padx=10, fill=tk.X)

        # Inicializar algoritmos
        self.cuadrados_medios = CuadradosMedios(self.contenido_frame, self.lista_r)
        self.productos_medios = ProductosMedios(self.contenido_frame, self.lista_r)
        self.multiplicador_constante = MultiplicadorConstante(self.contenido_frame, self.lista_r)

        # Mostrar Cuadrados Medios por defecto
        self.mostrar_cuadrados_medios()

    def mostrar_cuadrados_medios(self):
        self.cuadrados_medios.mostrar()

    def mostrar_productos_medios(self):
        self.productos_medios.mostrar()

    def mostrar_multiplicador_constante(self):
        self.multiplicador_constante.mostrar()

    def abrir_prueba_medias(self):
        PruebaMedias(self.root, self.lista_r)

    def abrir_prueba_varianza(self):
        PruebaVarianza(self.root, self.lista_r)

    def abrir_prueba_uniformidad(self):
        PruebaUniformidad(self.root, self.lista_r)
        
if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()