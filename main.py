import flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = "Registro de Eventos"
    page.padding = 20

    eventos_guardados = []  

    titulo = ft.Text(
        "REGISTRO DE EVENTOS",
        size=24,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.RED
    )

    nombre = ft.TextField(
        label="Nombre del evento",
        hint_text="Ej. Conferencia de Ciencia",
        max_length=50
    )

    T_event = ft.Dropdown(
        label="Tipo de evento",
        options=[
            ft.dropdown.Option("Conferencia"),
            ft.dropdown.Option("Taller"),
            ft.dropdown.Option("Reunión"),
        ],
        value=""
    )

    modo = ft.RadioGroup(
        content=ft.Row([
            ft.Radio(value="Presencial", label="Presencial"),
            ft.Radio(value="Virtual", label="Virtual"),
        ]),
        value="presencial"
    )

    inscripcion = ft.Checkbox(
        label="¿Requiere inscripción previa?",
        value=False
    )

    duracion = ft.Slider(
        min=1,
        max=8,
        divisions=7,
        label="{value} horas",
        value=1
    )
    

    fecha_texto = ft.Text("")

    def cambiar_fecha(e):
        fecha = e.control.value 
        fecha_texto.value = f"Fecha: {fecha.strftime('%d/%m/%Y')}"
        page.update()
    date_picker = ft.DatePicker(on_change=cambiar_fecha)

    page.overlay.append(date_picker)

    def abrir_fecha(e):
        date_picker.open = True
        page.update()

    boton_fecha = ft.Button(
        "Seleccionar fecha",
        on_click=abrir_fecha
    )
    resumen = ft.Text(
        value="",
        size=20,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.RED
    )

    lista_eventos = ft.ListView()

    def M_resumen(e):
        if not nombre.value.strip():
            resumen.value = "El nombre del evento no puede estar vacío."
            resumen.color = ft.Colors.RED
        else:
            texto_evento = (
            f"Nombre: {nombre.value}\n"
            f"Tipo: {T_event.value}\n"
            f"Modo: {modo.value}\n"
            f"Inscripción: {'Sí' if inscripcion.value else 'No'}\n"
            f"Duración: {int(duracion.value)} hrs\n"
            f"{fecha_texto.value}"
            
        )
            resumen.value = texto_evento
            resumen.weight = ft.FontWeight.BOLD
        page.update()
        
        eventos_guardados.append(texto_evento)

        lista_eventos.controls.append(ft.Text(texto_evento))
        page.update()

    boton = ft.Button(
    "Mostrar resumen",
    on_click=M_resumen,
    style=ft.ButtonStyle(
        bgcolor=ft.Colors.GREEN,
        color=ft.Colors.WHITE
    )
)

    page.add(
        ft.Column(
            [
                titulo,
                nombre,
                T_event,
                modo,
                inscripcion,
                duracion,
                boton_fecha,
                fecha_texto,
                boton,
                ft.Divider(),
                ft.Text("Eventos guardados:", weight=ft.FontWeight.BOLD),
                lista_eventos
            ],
            spacing=13,
            scroll=ft.ScrollMode.AUTO
        )
    )

ft.app(target=main)