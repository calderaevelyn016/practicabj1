import flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = "Registro de Eventos"
    page.padding = 30
    page.scroll = "adaptive"
    
    titulo = ft.Text(
        "REGISTRO DE EVENTOS",
        size=24,
        weight="bold",
        color="blue"
    )
    
    nombre = ft.TextField(
        label="Nombre del evento",
        hint_text="Ej: Conferencia"
    )
    
    tipo = ft.Dropdown(
        label="Tipo de evento",
        options=[
            ft.dropdown.Option("Conferencia"),
            ft.dropdown.Option("Taller"),
            ft.dropdown.Option("Reunion")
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
        label="Requiere inscripcion previa",
        value=False
    )
    
    duracion = ft.Slider(
        min=1,
        max=8,
        divisions=7,
        value=4,
        label="{value} horas"
    )
    
    texto_duracion = ft.Text("Duracion: 4 horas")
    
    def cambiar_duracion(e):
        texto_duracion.value = f"Duracion: {int(duracion.value)} horas"
        page.update()
    
    duracion.on_change = cambiar_duracion
    
    fecha_texto = ft.Text("Fecha: No seleccionada")
    
    fecha_input = ft.TextField(
        label="Fecha (DD/MM/AAAA)",
        hint_text="Ej: 25/12/2024",
        width=200
    )
    
    def actualizar_fecha(e):
        if fecha_input.value != "":
            fecha_texto.value = f"Fecha: {fecha_input.value}"
            page.update()
    
    boton_confirmar_fecha = ft.ElevatedButton(
        "Confirmar fecha",
        on_click=actualizar_fecha
    )
    
    resumen = ft.Text("", size=14)
    
    lista_eventos = ft.ListView(spacing=10, padding=10, height=200)
    
    def guardar_evento(e):
        if nombre.value == "" or nombre.value is None:
            resumen.value = "Error: Escribe el nombre"
            resumen.color = "red"
            page.update()
            return
            
        fecha_guardar = fecha_texto.value.replace("Fecha: ", "")
        
        if inscripcion.value == True:
            texto_ins = "Si"
        else:
            texto_ins = "No"
            
        texto_evento = ft.Text(f"{nombre.value} - {tipo.value} - {fecha_guardar} - {int(duracion.value)}h")
        lista_eventos.controls.append(texto_evento)
        page.update()
    
    def mostrar_resumen(e):
        if nombre.value == "" or nombre.value is None:
            resumen.value = "ERROR: El nombre es obligatorio"
            resumen.color = "red"
        else:
            if inscripcion.value == True:
                texto_ins = "Si"
            else:
                texto_ins = "No"
            
            fecha_resumen = fecha_texto.value.replace("Fecha: ", "")
            
            resumen.value = f"""
NOMBRE: {nombre.value}
TIPO: {tipo.value}
MODALIDAD: {modalidad.value}
FECHA: {fecha_resumen}
INSCRIPCION: {texto_ins}
DURACION: {int(duracion.value)} horas
            """
            resumen.color = "black"
        page.update()
    
    boton_resumen = ft.ElevatedButton(
        "Mostrar resumen",
        on_click=mostrar_resumen,
        bgcolor="green",
        color="white"
    )
    
    boton_guardar = ft.ElevatedButton(
        "Guardar evento",
        on_click=guardar_evento,
        bgcolor="blue",
        color="white"
    )
    
    linea = ft.Divider(height=20)
    
    page.add(
        titulo,
        nombre,
        tipo,
        ft.Text("Modalidad:"),
        modalidad,
        inscripcion,
        ft.Text("Duracion:"),
        duracion,
        texto_duracion,
        ft.Text("Fecha del evento:"),
        fecha_input,
        boton_confirmar_fecha,
        fecha_texto,
        boton_resumen,
        linea,
        ft.Text("RESUMEN:", weight="bold"),
        resumen,
        linea,
        boton_guardar,
        ft.Text("EVENTOS GUARDADOS:", weight="bold"),
        lista_eventos
    )

if __name__ == "__main__":
    ft.app(target=main)