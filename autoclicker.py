import time
import tkinter as tk

import keyboard
import pyautogui

TECLA_INICIAR = "f6"
TECLA_PARAR = "f7"
ESPERA_INICIAL = 3  # segundos para cambiar a la ventana donde se quiere usar

activo = False
segundos = 0
accion = ""
proxima = 0


def iniciar():
    global activo, segundos, accion, proxima

    if activo:
        return

    try:
        segundos = float(entrada_segundos.get().replace(",", "."))
    except ValueError:
        mostrar_estado("Los segundos tienen que ser un número", "red")
        return

    if segundos <= 0:
        mostrar_estado("Los segundos tienen que ser mayores a 0", "red")
        return

    accion = entrada_accion.get().strip().lower()
    if accion != "click" and not pyautogui.isValidKey(accion):
        mostrar_estado("Tecla no válida (ej: space, w, click)", "red")
        return

    activo = True
    proxima = time.time() + ESPERA_INICIAL
    ventana.focus_set()  # para que la barra espaciadora no apriete un botón
    mostrar_estado("ACTIVO", "green")


def detener():
    global activo
    activo = False
    mostrar_estado("DETENIDO", "black")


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

    if keyboard.is_pressed(TECLA_INICIAR):
        iniciar()
    if keyboard.is_pressed(TECLA_PARAR):
        detener()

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

tk.Button(ventana, text="Iniciar (F6)", width=14, command=iniciar).grid(row=2, column=0, pady=10)
tk.Button(ventana, text="Detener (F7)", width=14, command=detener).grid(row=2, column=1, pady=10)

etiqueta_estado = tk.Label(ventana, text="DETENIDO", font=("Arial", 11, "bold"))
etiqueta_estado.grid(row=3, column=0, columnspan=2)

lista = tk.Listbox(ventana, height=5, width=40)
lista.grid(row=4, column=0, columnspan=2, pady=8)

revisar()
ventana.mainloop()
