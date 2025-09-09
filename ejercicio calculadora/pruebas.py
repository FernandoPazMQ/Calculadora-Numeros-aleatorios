import tkinter as tk
from tkinter import ttk, messagebox
from scipy.stats import chi2, norm
import math
import matplotlib.pyplot as plt
from abc import ABC, abstractmethod
import pandas as pd

class PruebaBase(ABC):
    def __init__(self, parent, lista_r):
        self.ventana = tk.Toplevel(parent)
        self.ventana.geometry("400x300")
        self.lista_r = lista_r
        self.crear_interfaz()

    @abstractmethod
    def crear_interfaz(self):
        pass

    @abstractmethod
    def calcular(self):
        pass

    def cargar_datos(self):
        pass

class PruebaMedias(PruebaBase):
    def crear_interfaz(self):
        self.ventana.title("Prueba de Medias")
        tk.Label(self.ventana, text="Prueba de Medias", font=("Arial", 12)).pack(pady=10)
        tk.Label(self.ventana, text="Valores rᵢ (separados por coma):").pack()
        self.entry_valores = tk.Entry(self.ventana, width=40)
        self.entry_valores.pack()
        tk.Label(self.ventana, text="Nivel de significancia α (ej. 0.05):").pack()
        self.entry_alpha = tk.Entry(self.ventana)
        self.entry_alpha.insert(0, "0.05")
        self.entry_alpha.pack()
        frame_botones = tk.Frame(self.ventana)
        frame_botones.pack(pady=10)
        tk.Button(frame_botones, text="Calcular", command=self.calcular).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Cargar Datos Generados", command=self.cargar_datos).pack(side=tk.LEFT, padx=5)

    def calcular(self):
        try:
            r_values = list(map(float, self.entry_valores.get().split(",")))
            alpha = float(self.entry_alpha.get())
            n = len(r_values)
            media = sum(r_values) / n
            z0 = abs((media - 0.5) * math.sqrt(12 * n))
            z_critico = norm.ppf(1 - alpha / 2)

            conclusion = "✅ Se acepta H₀ (media consistente con uniformidad)" if z0 < z_critico else "❌ Se rechaza H₀ (media no consistente con uniformidad)"
            messagebox.showinfo("Resultado",
                                f"Media muestral = {media:.4f}\n"
                                f"Z₀ = {z0:.4f}\n"
                                f"Z crítico (α={alpha}) = {z_critico:.4f}\n"
                                f"{conclusion}", parent=self.ventana)
        except:
            messagebox.showerror("Error", "Entrada inválida", parent=self.ventana)

    def cargar_datos(self):
        if self.lista_r:
            self.entry_valores.delete(0, tk.END)
            self.entry_valores.insert(0, ','.join(map(str, self.lista_r)))
        else:
            messagebox.showwarning("Advertencia", "No hay datos generados para cargar", parent=self.ventana)

class PruebaVarianza(PruebaBase):
    def crear_interfaz(self):
        self.ventana.title("Prueba de Varianza")
        tk.Label(self.ventana, text="Prueba de Varianza", font=("Arial", 12)).pack(pady=10)
        tk.Label(self.ventana, text="Valores rᵢ (separados por coma):").pack()
        self.entry_valores = tk.Entry(self.ventana, width=40)
        self.entry_valores.pack()
        tk.Label(self.ventana, text="Nivel de significancia α (ej. 0.05):").pack()
        self.entry_alpha = tk.Entry(self.ventana)
        self.entry_alpha.insert(0, "0.05")
        self.entry_alpha.pack()
        frame_botones = tk.Frame(self.ventana)
        frame_botones.pack(pady=10)
        tk.Button(frame_botones, text="Calcular", command=self.calcular).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Cargar Datos Generados", command=self.cargar_datos).pack(side=tk.LEFT, padx=5)

    def calcular(self):
        try:
            r_values = list(map(float, self.entry_valores.get().split(",")))
            alpha = float(self.entry_alpha.get())
            n = len(r_values)
            media = sum(r_values) / n
            varianza = sum((x - media) ** 2 for x in r_values) / (n - 1)
            chi2_calc = (n - 1) * varianza / (1/12)
            chi2_critico_inf = chi2.ppf(alpha / 2, n - 1)
            chi2_critico_sup = chi2.ppf(1 - alpha / 2, n - 1)

            conclusion = "✅ Se acepta H₀ (varianza consistente con uniformidad)" if chi2_critico_inf < chi2_calc < chi2_critico_sup else "❌ Se rechaza H₀ (varianza no consistente con uniformidad)"
            messagebox.showinfo("Resultado",
                                f"Varianza muestral = {varianza:.4f}\n"
                                f"Chi² calculado = {chi2_calc:.4f}\n"
                                f"Chi² crítico inferior (α={alpha}) = {chi2_critico_inf:.4f}\n"
                                f"Chi² crítico superior (α={alpha}) = {chi2_critico_sup:.4f}\n"
                                f"Grados de libertad = {n-1}\n"
                                f"{conclusion}", parent=self.ventana)
        except:
            messagebox.showerror("Error", "Entrada inválida", parent=self.ventana)

    def cargar_datos(self):
        if self.lista_r:
            self.entry_valores.delete(0, tk.END)
            self.entry_valores.insert(0, ','.join(map(str, self.lista_r)))
        else:
            messagebox.showwarning("Advertencia", "No hay datos generados para cargar", parent=self.ventana)

class PruebaUniformidad(PruebaBase):
    def crear_interfaz(self):
        self.ventana.title("Prueba Chi-Cuadrado de Uniformidad")
        tk.Label(self.ventana, text="Prueba Chi-Cuadrado de Uniformidad", font=("Arial", 12)).pack(pady=10)
        tk.Label(self.ventana, text="Tamaño de muestra (N):").pack()
        self.entry_n = tk.Entry(self.ventana)
        self.entry_n.pack()
        tk.Label(self.ventana, text="Número de intervalos (k):").pack()
        self.entry_k = tk.Entry(self.ventana)
        self.entry_k.pack()
        tk.Label(self.ventana, text="Nivel de significancia α (ej. 0.05):").pack()
        self.entry_alpha = tk.Entry(self.ventana)
        self.entry_alpha.insert(0, "0.05")
        self.entry_alpha.pack()
        tk.Label(self.ventana, text="Valores observados (Oi separados por coma):").pack()
        self.entry_observados = tk.Entry(self.ventana, width=40)
        self.entry_observados.pack()
        frame_botones = tk.Frame(self.ventana)
        frame_botones.pack(pady=10)
        tk.Button(frame_botones, text="Calcular", command=self.calcular).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Cargar Datos Generados", command=self.cargar_datos).pack(side=tk.LEFT, padx=5)

    def calcular(self):
        try:
            n = int(self.entry_n.get())
            k = int(self.entry_k.get())
            alpha = float(self.entry_alpha.get())
            observados = list(map(int, self.entry_observados.get().split(",")))

            if len(observados) != k:
                messagebox.showerror("Error", "Cantidad de observados ≠ k", parent=self.ventana)
                return
            
            esperado = n / k
            chi2_stat = sum((esperado - o) ** 2 / esperado for o in observados)
            gl = k - 1
            chi2_critico = chi2.ppf(1 - alpha, gl)

            conclusion = "✅ Se acepta H₀ (distribución uniforme)" if chi2_stat < chi2_critico else "❌ Se rechaza H₀ (distribución no uniforme)"

            # Crear una nueva ventana para mostrar el resultado
            ventana_resultado = tk.Toplevel(self.ventana)
            ventana_resultado.title("Resultado del Test Chi-Cuadrado")

            texto_resultado = (
                f"N = {n}, k = {k}, α = {alpha}\n"
                f"Chi² calculado = {chi2_stat:.4f}\n"
                f"Chi² crítico = {chi2_critico:.4f}\n"
                f"Grados de libertad = {gl}\n\n"
                f"{conclusion}"
            )

            label = tk.Label(ventana_resultado, text=texto_resultado, justify="left", font=("Arial", 12))
            label.pack(padx=20, pady=20)

            # Mostrar histograma
            if self.lista_r:
                plt.figure(figsize=(8, 6))
                plt.hist(self.lista_r, bins=k, edgecolor='black')
                plt.title('Histograma de Números Aleatorios Generados')
                plt.xlabel('Valor')
                plt.ylabel('Frecuencia')
                plt.show()

        except:
            messagebox.showerror("Error", "Entrada inválida", parent=self.ventana)

    def cargar_datos(self):
        if not self.lista_r:
            messagebox.showwarning("Advertencia", "No hay datos generados para cargar", parent=self.ventana)
            return
        k = int(self.entry_k.get()) if self.entry_k.get() else 10
        df = pd.DataFrame({'ri': self.lista_r})
        bins = pd.cut(df['ri'], bins=k)
        frecuencias = bins.value_counts().sort_index().tolist()
        self.entry_n.delete(0, tk.END)
        self.entry_n.insert(0, str(len(self.lista_r)))
        self.entry_observados.delete(0, tk.END)
        self.entry_observados.insert(0, ','.join(map(str, frecuencias)))
