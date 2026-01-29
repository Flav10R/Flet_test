import flet as ft
import json
import subprocess # Para ejecutar los otros archivos .py
import sys


def main(page: ft.Page):
    
    def salir_app(e):
        sys.exit() # Cierra el proceso por completo
        # --- Cargar Configuración ---
    with open("config.json", "r") as f:
        config = json.load(f)
    
    with open("sonda_info.json", "r") as f:
        sonda_data = json.load(f)

    # Aplicar preferencias gráficas del JSON
    page.bgcolor = config["estilo"]["color_fondo"]
    page.window_width = config["estilo"]["ancho_ventana"]
    page.window_height = config["estilo"]["alto_ventana"]
    page.padding = 30

    # --- Elementos de Texto ---
    txt_mensajes = ft.TextField(
        label="Mensajes del Sistema", 
        multiline=True, 
        read_only=True, 
        min_lines=3
    )
    
    txt_sonda_id = ft.TextField(
        label="Sonda ID (Número de Serie)", 
        value=sonda_data["serial_id"], 
        read_only=True,
        width=300
    )

    # --- Función para ejecutar módulos externos ---
    def ejecutar_modulo(e):
        nombre_comando = e.control.data # 'buscar_sonda' o 'leer_id'
        archivo_py = config["comandos"][nombre_comando]
        
        txt_mensajes.value = f"Iniciando: {archivo_py}..."
        page.update()

        try:
            # Ejecutamos el archivo .py configurado en el JSON
            subprocess.run(["python", archivo_py], check=True)
            txt_mensajes.value += f"\nEjecución exitosa de {archivo_py}."
        except Exception as ex:
            txt_mensajes.value += f"\nError al ejecutar {archivo_py}: {ex}"
        
        page.update()

    # --- Botones Dinámicos ---
    btn_buscar = ft.ElevatedButton(
        "Buscar Sonda", 
        icon="search",
        color=config["estilo"]["color_botones"],
        data="buscar_sonda",
        on_click=ejecutar_modulo
    )

    btn_leer_id = ft.ElevatedButton(
        "Leer ID Sonda", 
        icon="fingerprint",
        color=config["estilo"]["color_botones"],
        data="leer_id",
        on_click=ejecutar_modulo
    )
    btn_salir = ft.ElevatedButton(
        "Salir", 
        icon="exit_to_app", 
        color="white",
        bgcolor="red",
        on_click=salir_app
    )
    
    # --- Construcción de la Vista ---
    # --- Construcción de la Vista ---
    # --- Construcción de la Vista ---
    page.add(
        ft.Text("Panel de Control Guard Patrol", size=24, weight="bold"),
        ft.Divider(),
        ft.Row([btn_buscar, btn_leer_id, btn_salir], alignment=ft.MainAxisAlignment.START), # Aquí lo agregas
        ft.Container(height=20), 
        txt_sonda_id,
        txt_mensajes
    )

ft.run(main)