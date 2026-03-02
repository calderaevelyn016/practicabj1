import flet as ft

def main(page: ft.Page):
    page.title = "Formulario de Eventos"
    page.padding = 30
    page.scroll = "adaptive"
    
    titulo = ft.Text(
        "REGISTRO DE EVENTOS",
        size=24,
        weight="bold"
    )
    
    nombre = ft.TextField(
        label="Nombre del evento",
        hint_text="Ej: Feria de ciencias"
    )
    
    tipo = ft.Dropdown(
        label="Tipo de evento",
        options=[
            ft.dropdown.Option("Conferencia"),
            ft.dropdown.Option("Taller"),
            ft.dropdown.Option("Reunión")
        ],
        value="Conferencia"
    )
    
    modalidad = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="Presencial", label="Presencial"),
            ft.Radio(value="Virtual", label="Virtual")
        ]),
        value="Presencial"
    )
    
    inscripcion = ft.Checkbox(
        label="Requiere inscripción previa",
        value=False
    )
    
    duracion = ft.Slider(
        min=1,
        max=8,
        divisions=7,
        value=4,
        label="{value} horas"
    )
    
    texto_duracion = ft.Text("Duración seleccionada: 4 horas")
    
    def cambiar_duracion(e):
        texto_duracion.value = f"Duración seleccionada: {int(duracion.value)} horas"
        page.update()
    
    duracion.on_change = cambiar_duracion
    
    resumen = ft.Text("", size=14)
    
    def click_boton(e):
        if nombre.value == "" or nombre.value is None:
            resumen.value = "Error: Escribe el nombre del evento"
            resumen.color = "red"
        else:
            if inscripcion.value == True:
                texto_ins = "Sí"
            else:
                texto_ins = "No"
            
            resumen.value = f"""
    RESUMEN DEL EVENTO
    ────────────────────
    Nombre: {nombre.value}
    Tipo: {tipo.value}
    Modalidad: {modalidad.value}
    Inscripción previa: {texto_ins}
    Duración: {int(duracion.value)} horas
            """
            resumen.color = "black"
        page.update()
    
    boton = ft.ElevatedButton(
        "Mostrar resumen",
        on_click=click_boton,
        bgcolor="green",
        color="white"
    )
    
    linea = ft.Divider(height=20)
    
    page.add(
        titulo,
        nombre,
        tipo,
        ft.Text("Selecciona la modalidad:"),
        modalidad,
        inscripcion,
        ft.Text("Selecciona la duración:"),
        duracion,
        texto_duracion,
        boton,
        linea,
        ft.Text("RESUMEN:", weight="bold"),
        resumen
    )

if __name__ == "__main__":
    ft.app(target=main)