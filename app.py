import subprocess
import tkinter as tk
from tkinter import messagebox
import psutil
import os
import time
import webbrowser

# Caminho completo do manage.py
DJANGO_PATH = r"C:\Users\CSP3821\OneDrive - Companhia Siderurgica Nacional\Área de Trabalho\web automacao\monitor_linha\manage.py"

# Variável global para armazenar o processo
server_process = None

def iniciar_servidor():
    global server_process
    if servidor_ativo():
        messagebox.showinfo("Servidor", "O servidor já está em execução.")
        return

    try:
        # Inicia o servidor Django
        server_process = subprocess.Popen(
            ["python", DJANGO_PATH, "runserver", "127.0.0.1:8000"],
            creationflags=subprocess.CREATE_NO_WINDOW
        )

        # Aguarda o servidor subir
        time.sleep(5)

        # Abre no navegador padrão
        webbrowser.open("http://127.0.0.1:8000/")

        status_label.config(text="🟢 Servidor ativo", fg="green")
    except Exception as e:
        messagebox.showerror("Erro", f"Falha ao iniciar o servidor:\n{e}")

def parar_servidor():
    global server_process
    if not servidor_ativo():
        messagebox.showinfo("Servidor", "O servidor não está em execução.")
        return

    try:
        for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
            if proc.info['cmdline'] and "manage.py" in ' '.join(proc.info['cmdline']):
                proc.kill()
        server_process = None
        status_label.config(text="🔴 Servidor parado", fg="red")
    except Exception as e:
        messagebox.showerror("Erro", f"Falha ao parar o servidor:\n{e}")

def reiniciar_servidor():
    parar_servidor()
    time.sleep(1)
    iniciar_servidor()

def servidor_ativo():
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            if proc.info['cmdline'] and "manage.py" in ' '.join(proc.info['cmdline']):
                return True
        except (psutil.AccessDenied, psutil.ZombieProcess):
            continue
    return False

def atualizar_status():
    if servidor_ativo():
        status_label.config(text="🟢 Servidor ativo", fg="green")
    else:
        status_label.config(text="🔴 Servidor parado", fg="red")
    root.after(2000, atualizar_status)  # atualiza a cada 2 segundos

# --- INTERFACE TKINTER ---
root = tk.Tk()
root.title("Gerenciador Django Offline")
root.geometry("320x200")
root.resizable(False, False)

tk.Label(root, text="Controle do Servidor Django", font=("Arial", 12, "bold")).pack(pady=10)

status_label = tk.Label(root, text="Verificando...", font=("Arial", 10))
status_label.pack(pady=5)

frame_botoes = tk.Frame(root)
frame_botoes.pack(pady=10)

tk.Button(frame_botoes, text="Iniciar", width=10, command=iniciar_servidor).grid(row=0, column=0, padx=5)
tk.Button(frame_botoes, text="Parar", width=10, command=parar_servidor).grid(row=0, column=1, padx=5)
tk.Button(frame_botoes, text="Reiniciar", width=10, command=reiniciar_servidor).grid(row=0, column=2, padx=5)

atualizar_status()
root.mainloop()
