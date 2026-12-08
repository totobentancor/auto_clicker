import time
import tkinter as tk

import keyboard
import pyautogui

TECLAS = ["f1", "f2", "f3", "f4", "f5", "f6", "f7", "f8", "f9", "f10", "f11", "f12", "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
ESPERA_INICIAL = 3  # segundos para cambiar a la ventana donde se quiere usar

activo = False
segundos = 0
accion = ""
proxima = 0
anterior_iniciar = "f6"
anterior_parar = "f7"


def iniciar():
    global activo, segundos, accion, proxima

    if activo:
        return

    try:
        segundos = float(entrada_segundos.get().replace(",", "."))
    except ValueError:
        mostrar_estado("Los segundos tienen que ser un número", "red")
        return

    if not 0 < segundos <= 3600:
        mostrar_estado("Los segundos tienen que estar entre 0 y 3600", "red")
        return

    accion = entrada_accion.get().strip().lower()
    if accion != "click" and not pyautogui.isValidKey(accion):
        mostrar_estado("Tecla no válida (ej: space, w, click)", "red")
        return

    if tecla_iniciar.get() == tecla_parar.get():
        mostrar_estado("Iniciar y detener no pueden ser la misma tecla", "red")
        return

    if accion == tecla_iniciar.get() or accion == tecla_parar.get():
        mostrar_estado("La acción no puede ser una tecla de control", "red")
        return

    activo = True
    proxima = time.time() + ESPERA_INICIAL
    ventana.focus_set()  # para que la barra espaciadora no apriete un botón
    mostrar_estado("ACTIVO", "green")


def detener():
    global activo
    activo = False
    mostrar_estado("DETENIDO", "black")


# Se ejecuta al elegir una tecla en el menú de iniciar
def cambiar_iniciar(nueva):
    global anterior_iniciar
    detener()

    if nueva == tecla_parar.get():
        tecla_iniciar.set(anterior_iniciar)
        mostrar_estado("Esa tecla ya se usa para detener", "red")
    elif nueva == entrada_accion.get().strip().lower():
        tecla_iniciar.set(anterior_iniciar)
        mostrar_estado("Esa tecla ya se usa como acción", "red")
    else:
        anterior_iniciar = nueva


# Se ejecuta al elegir una tecla en el menú de detener
def cambiar_parar(nueva):
    global anterior_parar
    detener()

    if nueva == tecla_iniciar.get():
        tecla_parar.set(anterior_parar)
        mostrar_estado("Esa tecla ya se usa para iniciar", "red")
    elif nueva == entrada_accion.get().strip().lower():
        tecla_parar.set(anterior_parar)
        mostrar_estado("Esa tecla ya se usa como acción", "red")
    else:
        anterior_parar = nueva


def mostrar_estado(texto, color):
    etiqueta_estado.config(text=texto, fg=color)


def ejecutar_accion():
    if accion == "click":
        pyautogui.click()
        mensaje = "Click realizado"
    else:
        pyautogui.press(accion)
        mensaje = "Tecla '" + accion + "' presionada"

    lista.insert(0, time.strftime("%H:%M:%S") + "  " + mensaje)
    lista.delete(5, tk.END)  # solo quedan los últimos 5 mensajes


# Reemplaza al while True: se vuelve a llamar sola cada 100 ms
def revisar():
    global proxima

    if keyboard.is_pressed(tecla_parar.get()):
        detener()
    elif keyboard.is_pressed(tecla_iniciar.get()):
        # Si se está escribiendo en un cuadro, una letra no tiene que arrancar el programa
        escribiendo = isinstance(ventana.focus_get(), tk.Entry)
        if not (escribiendo and len(tecla_iniciar.get()) == 1):
            iniciar()

    if activo and time.time() >= proxima:
        ejecutar_accion()
        proxima = time.time() + segundos

    ventana.after(100, revisar)


ventana = tk.Tk()
ventana.title("Autoclicker")
ventana.resizable(False, False)
ventana.config(padx=20, pady=15)

tk.Label(ventana, text="Cada cuántos segundos:").grid(row=0, column=0, sticky="w", pady=4)
entrada_segundos = tk.Entry(ventana, width=12)
entrada_segundos.insert(0, "25")
entrada_segundos.grid(row=0, column=1)

tk.Label(ventana, text="Acción (tecla o click):").grid(row=1, column=0, sticky="w", pady=4)
entrada_accion = tk.Entry(ventana, width=12)
entrada_accion.insert(0, "space")
entrada_accion.grid(row=1, column=1)

tk.Label(ventana, text="Tecla para iniciar:").grid(row=2, column=0, sticky="w", pady=4)
tecla_iniciar = tk.StringVar(value="f6")
tk.OptionMenu(ventana, tecla_iniciar, *TECLAS, command=cambiar_iniciar).grid(row=2, column=1, sticky="ew")

tk.Label(ventana, text="Tecla para detener:").grid(row=3, column=0, sticky="w", pady=4)
tecla_parar = tk.StringVar(value="f7")
tk.OptionMenu(ventana, tecla_parar, *TECLAS, command=cambiar_parar).grid(row=3, column=1, sticky="ew")

tk.Button(ventana, text="Iniciar", width=14, command=iniciar).grid(row=4, column=0, pady=10)
tk.Button(ventana, text="Detener", width=14, command=detener).grid(row=4, column=1, pady=10)

etiqueta_estado = tk.Label(ventana, text="DETENIDO", font=("Arial", 11, "bold"))
etiqueta_estado.grid(row=5, column=0, columnspan=2)

lista = tk.Listbox(ventana, height=5, width=40)
lista.grid(row=6, column=0, columnspan=2, pady=8)

revisar()
ventana.mainloop()
