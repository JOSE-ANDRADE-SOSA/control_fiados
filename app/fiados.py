import flet as ft
from datetime import datetime
from app.database import (
    obtener_clientes,
    obtener_productos,
    buscar_producto,
    guardar_fiado,
    guardar_detalle_fiado,
    descontar_existencia,
)

def vista_fiados(page: ft.Page):

    clientes = obtener_clientes()
    productos = obtener_productos()

    dd_cliente = ft.Dropdown(
        label="Cliente",
        width=400,
        options=[
            ft.dropdown.Option(key=str(c[0]), text=c[1])
            for c in clientes
        ],
    )

    dd_producto = ft.Dropdown(
        label="Producto",
        width=400,
        options=[
            ft.dropdown.Option(key=str(p[0]), text=p[2])
            for p in productos
        ],
    )

    txt_precio = ft.TextField(label="Precio", width=150, read_only=True)
    txt_existencia = ft.TextField(label="Existencia", width=150, read_only=True)
    txt_cantidad = ft.TextField(label="Cantidad", width=150, value="1")
    txt_subtotal = ft.TextField(label="Subtotal", width=150, read_only=True, value="0.00")

    mensaje = ft.Text("", color="green")
    # ==========================
    # VARIABLES DE LA COMPRA
    # ==========================

    # Lista donde se irán guardando los productos agregados
    productos_agregados = []

    # Texto que mostrará el total de la compra
    txt_total = ft.Text(
        "TOTAL: $0.00",
        size=20,
        weight=ft.FontWeight.BOLD,
        color="blue",
    )

    # Tabla donde se mostrarán los productos agregados
    tabla = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("Código")),
            ft.DataColumn(ft.Text("Producto")),
            ft.DataColumn(ft.Text("Cantidad")),
            ft.DataColumn(ft.Text("Precio")),
            ft.DataColumn(ft.Text("Subtotal")),
            ft.DataColumn(ft.Text("Eliminar")),
        ],
        rows=[],
    )

    tabla_scroll = ft.Column(
        height=250,
        scroll=ft.ScrollMode.ALWAYS,
        controls=[
            tabla,
        ],
    )
        # Continúa en la Parte 2

    def cargar_producto(e):
        if not dd_producto.value:
            return

        producto = buscar_producto(int(dd_producto.value))

        if producto is None:
            return

        txt_precio.value = f"{producto[3]:.2f}"
        txt_existencia.value = str(producto[4])

        calcular_subtotal(None)

        page.update()


    def calcular_subtotal(e):
        try:
            precio = float(txt_precio.value or 0)
            cantidad = float(txt_cantidad.value or 0)

            subtotal = precio * cantidad

            txt_subtotal.value = f"{subtotal:.2f}"

        except ValueError:
            txt_subtotal.value = "0.00"

        page.update()

    def eliminar_producto(indice):

        productos_agregados.pop(indice)

        actualizar_tabla()    

    def actualizar_tabla():

            tabla.rows.clear()

            total = 0

            for indice, item in enumerate(productos_agregados):

                tabla.rows.append(

                    ft.DataRow(

                        cells=[

                            ft.DataCell(ft.Text(item["codigo"])),

                            ft.DataCell(ft.Text(item["nombre"])),

                            ft.DataCell(ft.Text(str(item["cantidad"]))),

                            ft.DataCell(
                                ft.Text(f"${item['precio']:.2f}")
                            ),

                            ft.DataCell(
                                ft.Text(f"${item['subtotal']:.2f}")
                            ),
                            
                            ft.DataCell(
                                ft.IconButton(
                                    icon=ft.icons.DELETE,
                                    icon_color="red",
                                    tooltip="Eliminar producto",
                                    on_click=lambda e, i=indice: eliminar_producto(i),
                                )
                            ),

                        ]

                     )
                )    
                       
                total += item["subtotal"]

            txt_total.value = f"TOTAL: ${total:.2f}"    

            page.update()


    def agregar_producto(e):

        print("Entré a agregar_producto")

        if dd_producto.value is None:

            mensaje.value = "Seleccione un producto."

            mensaje.color = "red"

            page.update()

            return

        producto = buscar_producto(int(dd_producto.value))

        if producto is None:

            mensaje.value = "Producto inexistente."

            mensaje.color = "red"

            page.update()

            return

        try:

            cantidad = float(txt_cantidad.value)

        except:

            cantidad = 0

        if cantidad <= 0:

            mensaje.value = "Cantidad incorrecta."

            mensaje.color = "red"

            page.update()

            return

        if cantidad > producto[4]:

            mensaje.value = "No hay suficiente existencia."

            mensaje.color = "red"

            page.update()

            return

        precio = float(producto[3])

        subtotal = precio * cantidad

       # Verificar si el producto ya existe en la lista
        encontrado = False

        for item in productos_agregados:

            if item["id"] == producto[0]:

                item["cantidad"] += cantidad
                item["subtotal"] = item["cantidad"] * item["precio"]

                encontrado = True
                break

        # Si no existe, agregarlo
        if not encontrado:

            productos_agregados.append(

                {

                    "id": producto[0],
                    "codigo": producto[1],
                    "nombre": producto[2],
                    "precio": precio,
                    "cantidad": cantidad,
                    "subtotal": subtotal,

                }

            )

        actualizar_tabla()

        dd_cliente.disabled = True

        print(productos_agregados)

        mensaje.value = "Producto agregado."

        mensaje.color = "green"

        dd_producto.value = None

        txt_precio.value = ""

        txt_existencia.value = ""

        txt_cantidad.value = "1"

        txt_subtotal.value = "0.00"

        page.update()

    def guardar_venta_fiada(e):

        if len(productos_agregados) == 0:
            mensaje.value = "No hay productos para guardar."
            mensaje.color = "red"
            page.update()
            return

        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        total = sum(item["subtotal"] for item in productos_agregados)

        id_fiado = guardar_fiado(
            int(dd_cliente.value),
            fecha,
            total
        )

        print("ID DEL FIADO:", id_fiado)

        for item in productos_agregados:

            guardar_detalle_fiado(
                id_fiado,
                item["id"],
                item["cantidad"],
                item["precio"],
                item["subtotal"]
            )

            descontar_existencia(
                item["id"],
                item["cantidad"]
            )

        mensaje.value = f"Fiado guardado. ID: {id_fiado}"
        mensaje.color = "green"

        productos_agregados.clear()

        print(productos_agregados)

        actualizar_tabla()

        dd_cliente.value = None
        dd_producto.value = None
        dd_cliente.disabled = False

        txt_precio.value = ""
        txt_existencia.value = ""
        txt_cantidad.value = "1"
        txt_subtotal.value = "0.00"

        page.update()       

    def confirmar_guardado(e):

        dlg = ft.AlertDialog(
            modal=True,
            title=ft.Text("Guardar venta"),
            content=ft.Text("¿Desea guardar esta venta fiada?"),

            actions=[

                ft.TextButton(
                    "Cancelar",
                    on_click=lambda e: cerrar_dialogo(),
                ),

                ft.ElevatedButton(
                    "Guardar",
                    icon=ft.icons.SAVE,
                    on_click=lambda e: guardar_confirmado(),
                ),

            ],

            actions_alignment=ft.MainAxisAlignment.END,
        )


        def cerrar_dialogo():
            dlg.open = False
            page.update()


        def guardar_confirmado():

            dlg.open = False

            guardar_venta_fiada(None)

            page.update()


        page.dialog = dlg
        dlg.open = True
        page.update()
    
    def limpiar(e):

        productos_agregados.clear()

        actualizar_tabla()

        dd_cliente.value = None
        dd_producto.value = None
        dd_cliente.disabled = False

        txt_precio.value = ""
        txt_existencia.value = ""
        txt_cantidad.value = "1"
        txt_subtotal.value = "0.00"

        mensaje.value = ""

        page.update()


    dd_producto.on_change = cargar_producto
    txt_cantidad.on_change = calcular_subtotal


    return ft.View(
        "/fiados",
        scroll=ft.ScrollMode.AUTO,
        controls=[

            ft.Text(
                "NUEVA VENTA FIADA",
                size=30,
                weight=ft.FontWeight.BOLD,
            ),

            ft.Divider(),

            dd_cliente,

            dd_producto,

            ft.Row(
                controls=[
                    txt_precio,
                    txt_existencia,
                ]
            ),

            ft.Row(
                controls=[
                    txt_cantidad,
                    txt_subtotal,
                ]
            ),

            ft.Row(
                controls=[

                    ft.ElevatedButton(
                        "Agregar Producto",
                        icon=ft.icons.ADD,
                        on_click=agregar_producto,
                    ),

                    ft.ElevatedButton(
                        "Limpiar",
                        icon=ft.icons.CLEANING_SERVICES,
                        on_click=limpiar,
                    ),

                ]
            ),

            
            mensaje,

            ft.Container(height=10),

            ft.Divider(),

            tabla_scroll,

            ft.Divider(),

            txt_total,

            ft.Divider(),

            ft.ElevatedButton(
                "💾 Guardar Fiado",
                icon=ft.icons.SAVE,
                on_click=confirmar_guardado,
            ),

            ft.Divider(),

            ft.ElevatedButton(
                "⬅ Regresar",
                on_click=lambda e: page.go("/"),
            ),

        ],
    )
