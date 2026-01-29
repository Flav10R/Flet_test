import flet as ft
# Funcion para salir
def salir_app(e):
        page.window_destroy()

def main(page: ft.Page):
    # Configuración de la ventana
    page.title = "Mi App con Flet"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    
    # Creamos un texto y lo añadimos a la página
    texto = ft.Text("¡Funciona! Flet está listo.", size=30, color="blue")
    
    page.add(
        ft.Row(
            [texto],
            alignment=ft.MainAxisAlignment.CENTER
        )
    )

# Ejecuta la aplicación
if __name__ == "__main__":
   ft.run(main)