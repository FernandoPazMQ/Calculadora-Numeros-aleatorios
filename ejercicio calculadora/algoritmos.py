from abc import ABC, abstractmethod
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd

class AlgoritmoBase(ABC):
    def __init__(self, contenedor, lista_r):
        self.contenedor = contenedor
        self.lista_r = lista_r
        self.tree = None

    def mostrar(self):
        for widget in self.contenedor.winfo_children():
            widget.destroy()
        self.crear_interfaz()

    @abstractmethod
    def crear_interfaz(self):
        pass

    @abstractmethod
    def generar(self):
        pass

    def limpiar(self):
        for entry in self.entries:
            entry.delete(0, tk.END)
        if self.tree:
            for row in self.tree.get_children():
                self.tree.delete(row)
        self.lista_r.clear()

    def exportar_excel(self):
        if not self.lista_r:
            messagebox.showerror("Error", "No hay datos para exportar")
            return
        
        # Crear los datos para el DataFrame
        data = {
            'Yi': [f'Y{i}' for i in range(len(self.lista_r))],
            'Valor': ['' for _ in self.lista_r],
            'Xi': ['' for _ in self.lista_r],
            'ri': self.lista_r
        }
        df = pd.DataFrame(data)
        
        # Abrir diálogo para elegir ubicación y nombre del archivo
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            initialfile="numeros_aleatorios.xlsx",
            title="Guardar archivo Excel"
        )
        
        # Verificar si se seleccionó un archivo
        if file_path:
            try:
                df.to_excel(file_path, index=False)
                messagebox.showinfo("Éxito", f"Datos exportados a {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo guardar el archivo: {str(e)}")
        else:
            messagebox.showinfo("Cancelado", "Exportación cancelada")

class CuadradosMedios(AlgoritmoBase):
    def crear_interfaz(self):
        tk.Label(self.contenedor, text="Cuadrados Medios", font=("Arial", 12)).pack(pady=10)
        tk.Label(self.contenedor, text="Semilla (X₀):").pack()
        self.entry_semilla = tk.Entry(self.contenedor)
        self.entry_semilla.pack()
        tk.Label(self.contenedor, text="Cantidad de números:").pack()
        self.entry_n = tk.Entry(self.contenedor)
        self.entry_n.pack()
        self.entries = [self.entry_semilla, self.entry_n]

        frame_botones = tk.Frame(self.contenedor)
        frame_botones.pack(pady=10)
        tk.Button(frame_botones, text="Generar", command=self.generar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Limpiar", command=self.limpiar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Exportar a Excel", command=self.exportar_excel).pack(side=tk.LEFT, padx=5)

        columns = ("Yi", "Valor", "Xi", "ri")
        self.tree = ttk.Treeview(self.contenedor, columns=columns, show="headings", height=8)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
        self.tree.pack(padx=10, pady=10, fill=tk.BOTH)

    def generar(self):
        try:
            semilla = int(self.entry_semilla.get())
            n = int(self.entry_n.get())
            d = 4  # Fijar d a 4 constante

            # Advertencia si la semilla es impar
            if semilla % 2 != 0:
                messagebox.showwarning("Advertencia", "La semilla es impar, lo que puede generar secuencias incoherentes o cortas. Continuando...")

            for row in self.tree.get_children():
                self.tree.delete(row)
            self.lista_r.clear()

            x = semilla
            advertencia_mostrada = False
            for i in range(n):
                # Elevar al cuadrado
                cuadrado = x * x
                str_cuadrado = str(cuadrado)

                # Asegurar que tenga longitud par rellenando con ceros a la izquierda si es impar
                if len(str_cuadrado) % 2 != 0:
                    str_cuadrado = '0' + str_cuadrado

                # Calcular posición para extraer 4 dígitos del medio
                medio = len(str_cuadrado) // 2
                inicio = medio - 2
                fin = medio + 2

                # Ajustar límites si es necesario
                if inicio < 0:
                    inicio = 0
                if fin > len(str_cuadrado):
                    fin = len(str_cuadrado)

                # Extraer los dígitos del medio
                digitos_medios = str_cuadrado[inicio:fin]
                nuevo_num = int(digitos_medios) if digitos_medios else 0
                numero_aleatorio = nuevo_num / 10000.0  # Dividir por 10^4 para d=4

                # Guardar en la lista y tabla
                self.lista_r.append(numero_aleatorio)
                self.tree.insert("", tk.END, values=(f"Y{i}", cuadrado, nuevo_num, f"{numero_aleatorio:.4f}"))

                # Actualizar semilla para la siguiente iteración
                x = nuevo_num

                # Advertencia si x == 0, pero continuar
                if x == 0 and not advertencia_mostrada:
                    messagebox.showwarning("Advertencia", f"La secuencia colapsó a cero en la iteración {i+1}. Los valores siguientes serán 0.")
                    advertencia_mostrada = True
        except ValueError:
            messagebox.showerror("Error", "Entrada inválida (verifica que sean números enteros)")

class ProductosMedios(AlgoritmoBase):
    def crear_interfaz(self):
        tk.Label(self.contenedor, text="Multiplicación (Productos Medios)", font=("Arial", 12)).pack(pady=10)
        tk.Label(self.contenedor, text="Semillas (separadas por coma):").pack()
        self.entry_semillas = tk.Entry(self.contenedor, width=30)
        self.entry_semillas.pack()
        tk.Label(self.contenedor, text="Cantidad de números:").pack()
        self.entry_n = tk.Entry(self.contenedor)
        self.entry_n.pack()
        tk.Label(self.contenedor, text="Dígitos (D):").pack()
        self.entry_d = tk.Entry(self.contenedor)
        self.entry_d.pack()
        self.entries = [self.entry_semillas, self.entry_n, self.entry_d]

        frame_botones = tk.Frame(self.contenedor)
        frame_botones.pack(pady=10)
        tk.Button(frame_botones, text="Generar", command=self.generar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Limpiar", command=self.limpiar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Exportar a Excel", command=self.exportar_excel).pack(side=tk.LEFT, padx=5)

        columns = ("Yi", "Valor", "Xi", "ri")
        self.tree = ttk.Treeview(self.contenedor, columns=columns, show="headings", height=8)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
        self.tree.pack(padx=10, pady=10, fill=tk.BOTH)

    def generar(self):
        try:
            semillas = self.entry_semillas.get().split(",")
            semillas = [int(s.strip()) for s in semillas]
            n = int(self.entry_n.get())
            d = int(self.entry_d.get())

            if d < 3:
                messagebox.showerror("Error", "El número de dígitos D debe ser >= 3")
                return
            if len(semillas) < 2:
                messagebox.showerror("Error", "Se necesitan al menos 2 semillas")
                return

            for row in self.tree.get_children():
                self.tree.delete(row)
            self.lista_r.clear()

            x = semillas[:]
            for i in range(n):
                y = (x[-2] * x[-1])
                y_str = str(y).zfill(2 * d)
                inicio = (len(y_str) - d) // 2
                nuevo = int(y_str[inicio:inicio + d])
                r = nuevo / (10 ** d)
                self.lista_r.append(r)
                self.tree.insert("", tk.END, values=(f"Y{i}", y, nuevo, f"{r:.4f}"))
                x.append(nuevo)
        except:
            messagebox.showerror("Error", "Entrada inválida")

class MultiplicadorConstante(AlgoritmoBase):
    def crear_interfaz(self):
        tk.Label(self.contenedor, text="Multiplicador Constante", font=("Arial", 12)).pack(pady=10)
        tk.Label(self.contenedor, text="Semilla (X₀):").pack()
        self.entry_semilla = tk.Entry(self.contenedor)
        self.entry_semilla.pack()
        tk.Label(self.contenedor, text="Constante (a):").pack()
        self.entry_a = tk.Entry(self.contenedor)
        self.entry_a.pack()
        tk.Label(self.contenedor, text="Dígitos (D):").pack()
        self.entry_d = tk.Entry(self.contenedor)
        self.entry_d.pack()
        tk.Label(self.contenedor, text="Cantidad de números:").pack()
        self.entry_n = tk.Entry(self.contenedor)
        self.entry_n.pack()
        self.entries = [self.entry_semilla, self.entry_a, self.entry_d, self.entry_n]

        frame_botones = tk.Frame(self.contenedor)
        frame_botones.pack(pady=10)
        tk.Button(frame_botones, text="Generar", command=self.generar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Limpiar", command=self.limpiar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Exportar a Excel", command=self.exportar_excel).pack(side=tk.LEFT, padx=5)

        columns = ("Yi", "Valor", "Xi", "ri")
        self.tree = ttk.Treeview(self.contenedor, columns=columns, show="headings", height=8)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, anchor="center")
        self.tree.pack(padx=10, pady=10, fill=tk.BOTH)

    def generar(self):
        try:
            semilla = int(self.entry_semilla.get())
            a = int(self.entry_a.get())
            d = int(self.entry_d.get())
            n = int(self.entry_n.get())

            if d < 3:
                messagebox.showerror("Error", "El número de dígitos D debe ser >= 3")
                return

            for row in self.tree.get_children():
                self.tree.delete(row)
            self.lista_r.clear()

            x = semilla
            for i in range(n):
                y = a * x
                y_str = str(y).zfill(2 * d)
                inicio = (len(y_str) - d) // 2
                x = int(y_str[inicio:inicio + d])
                r = x / (10 ** d)
                self.lista_r.append(r)
                self.tree.insert("", tk.END, values=(f"Y{i}", y, x, f"{r:.4f}"))
        except:
            messagebox.showerror("Error", "Entrada inválida")