import flet as ft
from app.database import (
    guardar_cliente,
    obtener_clientes,
    actualizar_cliente,
    eliminar_cliente,
)

def vista_clientes(page: ft.Page):

    txt_nombre = ft.TextField(label="Nombre", width=350)
    txt_telefono = ft.TextField(label="Teléfono", width=250)
    txt_direccion = ft.TextField(label="Dirección", width=500)
    txt_limite = ft.TextField(label="Límite de crédito", width=200, value="0")

    mensaje = ft.Text("", color="green")

    id_cliente = None

    txt_buscar = ft.TextField(
        label="🔍 Buscar cliente",
        width=400,
        on_change=lambda e: actualizar_tabla(),
    )

    tabla_clientes = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("ID")),
            ft.DataColumn(ft.Text("Nombre")),
            ft.DataColumn(ft.Text("Teléfono")),
            ft.DataColumn(ft.Text("Dirección")),
            ft.DataColumn(ft.Text("Límite")),
            ft.DataColumn(ft.Text("Editar")),
            ft.DataColumn(ft.Text("Eliminar")),
        ],
        rows=[],
    )

    tabla_scroll = ft.Container(
        content=ft.Column(
            controls=[tabla_clientes],
            scroll=ft.ScrollMode.ALWAYS,
        ),
        height=250,
    )

    def editar_cliente(cliente):

        nonlocal id_cliente

        id_cliente = cliente[0]

        txt_nombre.value = cliente[1]
        txt_telefono.value = cliente[2]
        txt_direccion.value = cliente[3]
        txt_limite.value = str(cliente[4])

        btn_guardar.text = "📝 Actualizar"
        btn_guardar.icon = ft.icons.EDIT

        page.update()

    def eliminar_cliente_ui(cliente):

        def confirmar(e):

            eliminar_cliente(cliente[0])

            mensaje.value = "Cliente eliminado correctamente."
            mensaje.color = "green"

            page.close(dialogo)

            actualizar_tabla()

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text("Eliminar cliente"),
            content=ft.Text(
                f"¿Está seguro de eliminar '{cliente[1]}'?"
            ),
            actions=[
                ft.TextButton(
                    "Cancelar",
                    on_click=lambda e: page.close(dialogo),
                ),
                ft.ElevatedButton(
                    "Eliminar",
                    color="white",
                    bgcolor="red",
                    on_click=confirmar,
                ),
            ],
        )

        page.open(dialogo)

    def actualizar_tabla():

        tabla_clientes.rows.clear()

        clientes = obtener_clientes()

        print("CLIENTES:")
        print(clientes)

        texto = txt_buscar.value.lower().strip()

        if texto != "":
            clientes = [
                c for c in clientes
                if texto in c[1].lower()
                or texto in c[2].lower()
                or texto in c[3].lower()
            ]

        for cliente in clientes:

            tabla_clientes.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(cliente[0]))),
                        ft.DataCell(ft.Text(cliente[1])),
                        ft.DataCell(ft.Text(cliente[2])),
                        ft.DataCell(ft.Text(cliente[3])),
                        ft.DataCell(ft.Text(f"${cliente[4]:.2f}")),

                        ft.DataCell(
                            ft.IconButton(
                                icon=ft.icons.EDIT,
                                icon_color="blue",
                                tooltip="Editar cliente",
                                on_click=lambda e, c=cliente: editar_cliente(c),
                            )
                        ),

                        ft.DataCell(
                            ft.IconButton(
                                icon=ft.icons.DELETE,
                                icon_color="red",
                                tooltip="Eliminar cliente",
                                on_click=lambda e, c=cliente: eliminar_cliente_ui(c),
                            )
                        ),
                    ]
                )
            )

        page.update()

    def guardar(e):

        nonlocal id_cliente

        nombre = txt_nombre.value.strip()
        telefono = txt_telefono.value.strip()
        direccion = txt_direccion.value.strip()

        try:
            limite = float(txt_limite.value)
        except:
            limite = 0

        if nombre == "":
            mensaje.value = "Escribe el nombre del cliente."
            mensaje.color = "red"
            page.update()
            return

        if id_cliente is None:

            guardar_cliente(
                nombre,
                telefono,
                direccion,
                limite
            )

            mensaje.value = "Cliente guardado correctamente."

        else:

            actualizar_cliente(
                id_cliente,
                nombre,
                telefono,
                direccion,
                limite
            )

            mensaje.value = "Cliente actualizado correctamente."

            id_cliente = None

            btn_guardar.text = "💾 Guardar"
            btn_guardar.icon = ft.icons.SAVE

        

        mensaje.color = "green"

        txt_nombre.value = ""
        txt_telefono.value = ""
        txt_direccion.value = ""
        txt_limite.value = "0"

        actualizar_tabla()

    btn_guardar = ft.ElevatedButton(
        text="💾 Guardar",
        icon=ft.icons.SAVE,
        on_click=guardar,
    )

    def limpiar(e):

        nonlocal id_cliente

        txt_nombre.value = ""
        txt_telefono.value = ""
        txt_direccion.value = ""
        txt_limite.value = "0"

        id_cliente = None

        btn_guardar.text = "💾 Guardar"
        btn_guardar.icon = ft.icons.SAVE

        mensaje.value = ""

        page.update()

    actualizar_tabla()

    return ft.View(
    "/clientes",
    scroll=ft.ScrollMode.AUTO,
    controls=[
            ft.Text("CLIENTES", size=30, weight=ft.FontWeight.BOLD),
            ft.Divider(),
            txt_nombre,
            txt_telefono,
            txt_direccion,
            txt_limite,
            ft.Row(
                controls=[
                    btn_guardar,
            ft.ElevatedButton(
                "🧹 Limpiar",
                on_click=limpiar,
                ),
            ],
        ),
            mensaje,
            ft.Divider(),
            ft.Text("Clientes registrados", size=22, weight=ft.FontWeight.BOLD),
            txt_buscar,
            tabla_scroll,
            ft.Divider(),
            ft.ElevatedButton("⬅ Regresar", on_click=lambda e: page.go("/")),
        ],
    )
