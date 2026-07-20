import flet as ft
from app.estilos import *


def boton_menu(texto, icono, ruta, funcion):
    return ft.Container(
        margin=5,
        content=ft.ElevatedButton(
            text=texto,
            icon=icono,
            data=ruta,
            width=220,
            height=50,
            on_click=funcion,
        ),
    )


def titulo(texto):
    return ft.Text(
        texto,
        size=TITULO,
        weight=ft.FontWeight.BOLD,
        color=COLOR_PRINCIPAL,
    )


def subtitulo(texto):
    return ft.Text(
        texto,
        size=SUBTITULO,
        weight=ft.FontWeight.BOLD,
    )


def separador():
    return ft.Divider(thickness=1)