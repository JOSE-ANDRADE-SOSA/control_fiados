import flet as ft
from app.database import (
    guardar_producto,
    obtener_productos,
    actualizar_producto,
    eliminar_producto
)


def vista_productos(page: ft.Page):

    txt_codigo = ft.TextField(label="Código", width=200)
    txt_nombre = ft.TextField(label="Nombre del producto", width=400)
    txt_precio = ft.TextField(label="Precio", width=180, value="0")
    txt_existencia = ft.TextField(label="Existencia", width=180, value="0")

    mensaje = ft.Text("", color="green")
    
    id_producto = None

    txt_buscar = ft.TextField(
        label="🔍 Buscar producto",
        width=400,
    )

    tabla_productos = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Código")),
            ft.DataColumn(ft.Text("Nombre")),
            ft.DataColumn(ft.Text("Precio")),
            ft.DataColumn(ft.Text("Existencia")),
            ft.DataColumn(ft.Text("Editar")),
            ft.DataColumn(ft.Text("Eliminar")), 
        ],
        rows=[],
    )

    tabla_scroll = ft.Container(
        content=ft.Column(
            controls=[tabla_productos],
            scroll=ft.ScrollMode.ALWAYS,
        ),
        height=250,
    )

    def editar_producto(producto):

        nonlocal id_producto

        id_producto = producto[0]

        txt_codigo.value = producto[1]
        txt_nombre.value = producto[2]
        txt_precio.value = str(producto[3])
        txt_existencia.value = str(producto[4])

        btn_guardar.text = "Actualizar"
        btn_guardar.icon = ft.icons.EDIT

        page.update()

    def eliminar_producto_ui(producto):

        def confirmar(e):

            eliminar_producto(producto[0])

            dialog.open = False

            mensaje.value = "Producto eliminado correctamente."
            mensaje.color = "green"

            actualizar_tabla()

            page.update()

        def cancelar(e):

            dialog.open = False
            page.update()

        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Eliminar producto"),
            content=ft.Text(
                f"¿Está seguro de eliminar '{producto[2]}'?"
            ),
            actions=[
                ft.TextButton("Cancelar", on_click=cancelar),
                ft.ElevatedButton(
                    "Eliminar",
                    color="white",
                    bgcolor="red",
                    on_click=confirmar,
                ),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )

        page.dialog = dialog
        dialog.open = True
        page.update()   

    def actualizar_tabla():

        tabla_productos.rows.clear()

        productos = obtener_productos()

        texto = txt_buscar.value.lower().strip()

        if texto != "":
            productos = [
                p for p in productos
                if texto in p[1].lower()
                or texto in p[2].lower()
            ]

        print(productos)

        for p in productos:

            
                tabla_productos.rows.append( 
                    ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(p[1])),
                        ft.DataCell(ft.Text(p[2])),
                        ft.DataCell(ft.Text(f"${p[3]:.2f}")),
                        ft.DataCell(ft.Text(str(p[4]))),
                    
                        ft.DataCell(
                            ft.IconButton(
                                icon=ft.icons.EDIT,
                                icon_color="blue",
                                tooltip="Editar producto",
                               on_click=lambda e, producto=p: editar_producto(producto), 
                            )
                       ),

                       ft.DataCell(
                           ft.IconButton(
                                icon=ft.icons.DELETE,
                                icon_color="red",
                                tooltip="Eliminar producto",
                                on_click=lambda e, producto=p: eliminar_producto_ui(producto),
                            )
                        ),
                    ]
                )
            )        
            
        page.update()

    def guardar(e):

        nonlocal id_producto
        codigo = txt_codigo.value.strip()
        nombre = txt_nombre.value.strip()

        try:
            precio = float(txt_precio.value)
        except:
            precio = 0

        try:
            existencia = int(txt_existencia.value)
        except:
            existencia = 0

        if nombre == "":
            mensaje.value = "Escribe el nombre del producto."
            mensaje.color = "red"
            page.update()
            return

        if id_producto is None:

            guardar_producto(
                codigo,
                nombre,
                precio,
                existencia
            )

            mensaje.value = "Producto guardado correctamente."

        else:

            print("===== ACTUALIZANDO PRODUCTO =====")
            print("ID:", id_producto)
            print("Código:", codigo)
            print("Nombre:", nombre)
            print("Precio:", precio)
            print("Existencia:", existencia)
            
            actualizar_producto(
                id_producto,
                codigo,
                nombre,
                precio,
                existencia
            )

            mensaje.value = "Producto actualizado correctamente."

            id_producto = None

        btn_guardar.text = "Guardar"
        btn_guardar.icon = ft.icons.SAVE

        mensaje.color = "green"

        txt_codigo.value = ""
        txt_nombre.value = ""
        txt_precio.value = "0"
        txt_existencia.value = "0"

        actualizar_tabla()
        page.update()

        actualizar_tabla()
        page.update()

    def limpiar(e):

        nonlocal id_producto

        txt_codigo.value = ""
        txt_nombre.value = ""
        txt_precio.value = "0"
        txt_existencia.value = "0"

        id_producto = None

        btn_guardar.text = "💾 Guardar"
        btn_guardar.icon = ft.icons.SAVE

        mensaje.value = ""

        page.update()

    actualizar_tabla()

    txt_buscar.on_change = lambda e: actualizar_tabla()

    actualizar_tabla()

    txt_buscar.on_change = lambda e: actualizar_tabla()

    btn_guardar = ft.ElevatedButton(
        text="Guardar",
        icon=ft.icons.SAVE,
        on_click=guardar
    )    

    return ft.View(
        "/productos",
        scroll=ft.ScrollMode.AUTO,
        controls=[
            ft.Text("PRODUCTOS", size=30, weight=ft.FontWeight.BOLD),
            ft.Divider(),
            txt_codigo,
            txt_nombre,
            txt_precio,
            txt_existencia,
            ft.Row(
                controls=[
                    btn_guardar,

                    ft.ElevatedButton(
                        "🧹 Limpiar",
                        on_click=limpiar,
                    ),
                ]
            ),
            mensaje,
            ft.Divider(),
            ft.Text("Productos registrados", size=22, weight=ft.FontWeight.BOLD),
            txt_buscar,
            tabla_scroll,
            ft.Divider(),
            ft.ElevatedButton(
                "⬅ Regresar",
                on_click=lambda e: page.go("/")
            ),
        ],
    )
