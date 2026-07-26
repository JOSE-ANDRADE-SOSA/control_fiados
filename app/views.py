import flet as ft
from app.clientes import vista_clientes
from app.productos import vista_productos
from app.fiados import vista_fiados 
from app.estilos import *
from app.historial_fiados import vista_historial_fiados
from app.abonos import vista_abonos 
from app.database import obtener_fiados_pendientes 
from app.reportes import vista_reportes

def main(page: ft.Page):

    page.title = "Control de Fiados"
    page.window.width = 1000
    page.window.height = 700
    page.bgcolor = COLOR_FONDO

    def cambiar_ruta(e):
        page.go(e.control.data)

    def route_change(route):

        page.views.clear()

        if page.route == "/":

            page.views.append(
                ft.View(
                    "/",
                    controls=[
                        ft.Container(height=15),

                        ft.Text(
                            "CONTROL DE FIADOS",
                            size=TITULO,
                            weight=ft.FontWeight.BOLD,
                            color=COLOR_PRINCIPAL,
                        ),

                        ft.Divider(),
                        ft.Container(height=10),

                        ft.ElevatedButton(
                            "👤 Clientes",
                            width=ANCHO_BOTON,
                            height=ALTO_BOTON,
                            data="/clientes",
                            on_click=cambiar_ruta,
                        ),

                        ft.Container(height=5),

                        ft.ElevatedButton(
                            "📦 Productos",
                            width=ANCHO_BOTON,
                            height=ALTO_BOTON,
                            data="/productos",
                            on_click=cambiar_ruta,
                        ),
                        
                        ft.Container(height=5),

                        ft.ElevatedButton(
                            "📝 Nuevo Fiado",
                            width=ANCHO_BOTON,
                            height=ALTO_BOTON,
                            data="/fiados",
                            on_click=cambiar_ruta,
                        ),

                        ft.Container(height=5),

                        ft.ElevatedButton(
                            "📖 Historial de Fiados",
                            width=ANCHO_BOTON,
                            height=ALTO_BOTON,
                            data="/historial",
                            on_click=cambiar_ruta,
                        ),

                        ft.Container(height=5),

                        ft.ElevatedButton(
                            "💰 Registrar Abono",
                            width=ANCHO_BOTON,
                            height=ALTO_BOTON,
                            data="/abonos",
                            on_click=cambiar_ruta,
                        ),

                        ft.Container(height=5),

                        ft.ElevatedButton(
                            "📊 Reportes",
                            width=ANCHO_BOTON,
                            height=ALTO_BOTON,
                            data="/reportes",
                            on_click=cambiar_ruta,
                        ),

                        ft.Container(height=20),

                        ft.ElevatedButton(
                            "❌ Salir",
                            width=ANCHO_BOTON,
                            height=ALTO_BOTON,
                            on_click=lambda e: page.window.close(),
                        ),
                    ],
                )
            )
        elif page.route == "/clientes":
                 page.views.append(vista_clientes(page))

        elif page.route == "/productos":
            page.views.append(vista_productos(page))

        elif page.route == "/fiados":
                 page.views.append(vista_fiados(page))  

        elif page.route == "/historial":
                 page.views.append(vista_historial_fiados(page))  

        elif page.route == "/abonos":
                vista = vista_abonos(page)
                print(type(vista))
                page.views.append(vista)

        elif page.route == "/reportes":
                vista = vista_reportes(page)
                page.views.append(vista)

        page.update()

    page.on_route_change = route_change
    page.go("/")