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


# ======================================================
# BUSCADOR REUTILIZABLE
# ======================================================

class Buscador:

    def __init__(
        self,
        page,
        datos,
        texto="Buscar...",
        ancho=400,
        campo_texto=1,
        campo_extra=None,
        al_seleccionar=None,
    ):

        self.page = page
        self.datos = datos
        self.ancho = ancho
        self.campo_texto = campo_texto
        self.campo_extra = campo_extra
        self.al_seleccionar = al_seleccionar

        self.id_seleccionado = None
        self.texto_seleccionado = ""

        self.txt_buscar = ft.TextField(
            label=texto,
            width=ancho,
            on_change=self.buscar,
        )

        self.lista = ft.Column(
            spacing=2,
            visible=False,
        )

    def buscar(self, e):

        texto = self.txt_buscar.value.strip().lower()

        self.lista.controls.clear()

        if texto == "":

            self.lista.visible = False

            self.page.update()

            return

        encontrados = [

            item

            for item in self.datos

            if texto in str(item[self.campo_texto]).lower()

        ]

        for item in encontrados[:10]:

            if self.campo_extra is None:

                texto = str(item[self.campo_texto])

            else:

                texto = (
                    f"{item[self.campo_extra]} - "
                    f"{item[self.campo_texto]}"
                )

            self.lista.controls.append(

                ft.TextButton(

                text=texto,

                width=self.ancho,

                on_click=lambda e, item=item: self.seleccionar(item),

            )

        )

        self.lista.visible = len(encontrados) > 0

        self.page.update()

    def seleccionar(self, item):

        print("SELECCIONADO:", item)

        self.id_seleccionado = item[0]

        self.texto_seleccionado = item[self.campo_texto]

        self.txt_buscar.value = self.texto_seleccionado

        self.lista.controls.clear()

        self.lista.visible = False

        if self.al_seleccionar is not None:

            self.al_seleccionar(
                self.id_seleccionado,
                self.texto_seleccionado,
            )

        self.page.update()

    def control(self):

        return ft.Column(

            spacing=5,

            controls=[

                self.txt_buscar,

                self.lista,

            ],

        )