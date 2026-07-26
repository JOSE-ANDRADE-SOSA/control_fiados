import flet as ft

from datetime import datetime

from app.database import (
    obtener_clientes,
    obtener_fiados_pendientes,
    obtener_todos_fiados,
    obtener_fiados_archivados,
    obtener_fiado,
    total_abonado,
    saldo_fiado,
    buscar_cliente,
    guardar_abono,
    obtener_abonos,
    archivar_fiado,
    restaurar_fiado,
    eliminar_fiado,

)


def vista_abonos(page: ft.Page):

    clientes = obtener_clientes()

    opciones = []

    for c in clientes:

        opciones.append(
            ft.dropdown.Option(
                key=str(c[0]),
                text=c[1],
            )
        )

    txt_cliente = ft.Text(size=18)
    txt_total = ft.Text(size=18)
    txt_abonado = ft.Text(size=18)

    txt_saldo = ft.Text(
        size=20,
        weight=ft.FontWeight.BOLD,
        color="blue",
    )

    lbl_panel_cliente = ft.Text("👤 Cliente: Ninguno")

    lbl_panel_fiado = ft.Text("🧾 Fiado: Ninguno")

    lbl_panel_saldo = ft.Text("💰 Saldo pendiente: $0.00")

    historial = ft.ListView(
        height=250,
        spacing=5,
        auto_scroll=False,
    )

    txt_abono = ft.TextField(
        label="Monto del abono",
        width=250,
        keyboard_type=ft.KeyboardType.NUMBER,
    )

    fiado_seleccionado = None

    def buscar_clientes(e):

        texto = txt_buscar.value.strip().lower()

        lista_clientes.controls.clear()

        if texto == "":
            lista_clientes.visible = False
            page.update()
            return

        encontrados = 0

        for cliente in clientes:

            nombre = cliente[1]

            telefono = cliente[2]

            limite = cliente[4]

            if texto in nombre.lower():

                lista_clientes.controls.append(

                    ft.Card(

                        elevation=2,

                        content=ft.ListTile(

                            title=ft.Text(

                                nombre,

                                weight=ft.FontWeight.BOLD,

                                size=16,

                            ),

                            subtitle=ft.Text(

                                f"📞 {telefono}     💳 Límite: ${limite:,.2f}"

                            ),

                            on_click=lambda e, c=cliente: seleccionar_cliente(c),

                        ),

                    )

                )  

                encontrados += 1

            
        lista_clientes.visible = encontrados > 0

        page.update()

        def seleccionar_cliente(cliente):

            id_cliente = cliente[0]

            nombre = cliente[1]

            txt_buscar.value = nombre

            lista_clientes.controls.clear()

            lista_clientes.visible = False

            dd_fiado.value = str(id_cliente)

            mostrar_datos(None)

            page.update()

    txt_buscar = ft.TextField(
        label="Buscar cliente",
        hint_text="Escriba el nombre del cliente...",
        width=500,
        prefix_icon=ft.icons.SEARCH,
        on_change=buscar_clientes,
    )

    lista_clientes = ft.ListView(
        height=180,
        spacing=2,
        visible=False,
    )

    filtro_actual = "PENDIENTES"

    tabla_fiados = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("No.")),
            ft.DataColumn(ft.Text("Fecha")),
            ft.DataColumn(ft.Text("Total")),
            ft.DataColumn(ft.Text("Abonado")),
            ft.DataColumn(ft.Text("Saldo")),
            ft.DataColumn(ft.Text("Estado")),
            ft.DataColumn(ft.Text("Acción")),
        ],
        rows=[],
        )
        
    def mostrar_datos(e):

            nonlocal fiado_seleccionado, filtro_actual

            if dd_fiado.value is None:
                return

            cliente = buscar_cliente(int(dd_fiado.value))

            txt_cliente.value = f"Cliente: {cliente[1]}"

            tabla_fiados.rows.clear()

            if filtro_actual == "PENDIENTES":

                fiados = obtener_fiados_pendientes(cliente[0])

            elif filtro_actual == "TODOS":

                fiados = obtener_todos_fiados(cliente[0])

            else:

                fiados = obtener_fiados_archivados(cliente[0])

            if len(fiados) > 0:

                primer_fiado = obtener_fiado(fiados[0][0])

                fiado_seleccionado = primer_fiado[0]

                print("mostrar_datos:", fiado_seleccionado)

                txt_total.value = f"Total: ${primer_fiado[3]:.2f}"

                abonado = total_abonado(primer_fiado[0])

                txt_abonado.value = f"Abonado: ${abonado:.2f}"

                saldo = saldo_fiado(primer_fiado[0])

                txt_saldo.value = f"Saldo: ${saldo:.2f}"

                actualizar_historial(primer_fiado[0])

            for f in fiados:

                abonado = total_abonado(f[0])

                saldo = saldo_fiado(f[0])

                estado = "🟢 Pendiente" if saldo > 0 else "✅ Liquidado"

                tabla_fiados.rows.append(
                   ft.DataRow(
                       selected=False,
                       cells=[

                            ft.DataCell(ft.Text(str(f[0]))),

                            ft.DataCell(ft.Text(f[1])),

                            ft.DataCell(ft.Text(f"${f[2]:.2f}")),

                            ft.DataCell(ft.Text(f"${abonado:.2f}")),

                            ft.DataCell(ft.Text(f"${saldo:.2f}")),

                            ft.DataCell(

                                ft.Text(

                                    "PENDIENTE" if saldo > 0 else "LIQUIDADO",

                                    color=(
                                        ft.colors.ORANGE_700
                                            if saldo > 0
                                            else ft.colors.GREEN_700
                                    ),

                                    weight=ft.FontWeight.BOLD,

                                ),

                            ),

                            ft.DataCell(
                                ft.Row(
                                    controls=[

                                        ft.ElevatedButton(
                                            "Seleccionar",
                                            on_click=lambda e, id_fiado=f[0]: seleccionar_fiado(id_fiado),
                                        ),
                                
                                        (  
                                            ft.Row(
                                                controls=[
                                                    ft.IconButton(
                                                        icon=ft.icons.UNARCHIVE,
                                                        tooltip="Restaurar",
                                                        icon_color="green",
                                                        on_click=lambda e, id_fiado=f[0]: restaurar(id_fiado),
                                                    ),
                                                    ft.IconButton(
                                                        icon=ft.icons.DELETE,
                                                        tooltip="Eliminar definitivamente",
                                                        icon_color="red",
                                                        on_click=lambda e, id_fiado=f[0]: eliminar(id_fiado),
                                                    ),
                                                ],
                                                spacing=0,
                                            ) 
                                            if filtro_actual == "ARCHIVADOS" 
                                            else ft.IconButton(
                                                icon=ft.icons.ARCHIVE,
                                                tooltip="Archivar",
                                                icon_color="blue",
                                                on_click=lambda e, id_fiado=f[0]: archivar(id_fiado),
                                                visible=saldo == 0,
                                            )
                                        ),
                                    ],
                                    spacing=5,
                                ),
                            ),

                    ]
                )
            )
        
            #txt_total.value = f"Total: ${fiado[3]:.2f}"

            #abonado = total_abonado(fiado[0])
            #txt_abonado.value = f"Abonado: ${abonado:.2f}"

            #saldo = saldo_fiado(fiado[0])
            #txt_saldo.value = f"Saldo: ${saldo:.2f}"

            page.update()

    def restaurar(id_fiado):

        restaurar_fiado(id_fiado)

        dlg = ft.AlertDialog(
            title=ft.Text("Correcto"),
            content=ft.Text("El fiado fue restaurado."),
        )

        page.open(dlg)

        mostrar_datos(None)

        page.update()    

    def eliminar(id_fiado):

        def confirmar(e):

            eliminar_fiado(id_fiado)

            page.close(dialogo)

            dlg = ft.AlertDialog(
                title=ft.Text("Eliminado"),
                content=ft.Text("El fiado fue eliminado definitivamente."),
            )

            page.open(dlg)

            mostrar_datos(None)

            page.update()   


            def cancelar(e):

                page.close(dialogo)


            dialogo = ft.AlertDialog(

                modal=True,

                title=ft.Text("Confirmar eliminación"),

                content=ft.Text(
                    "¿Estás seguro de eliminar este fiado?\n\n"
                    "Esta acción no se puede deshacer."
                ),

                actions=[

                    ft.TextButton(
                        "Cancelar",
                        on_click=cancelar,
                    ),

                    ft.ElevatedButton(
                        "Eliminar",
                        color="white",
                        bgcolor="red",
                        on_click=confirmar,
                    ),

                ],

                actions_alignment=ft.MainAxisAlignment.END,

            )

            page.open(dialogo)

    def seleccionar_fiado(id_fiado):

            nonlocal fiado_seleccionado

            fiado_seleccionado = id_fiado

            print("seleccionar_fiado:", fiado_seleccionado)

            fiado = obtener_fiado(id_fiado)

            cliente = buscar_cliente(fiado[1])

            txt_cliente.value = f"Cliente: {cliente[1]}"

            txt_total.value = f"Total: ${fiado[3]:.2f}"

            abonado = total_abonado(id_fiado)

            txt_abonado.value = f"Abonado: ${abonado:.2f}"

            saldo = saldo_fiado(id_fiado)

            lbl_panel_cliente.value = f"👤 Cliente: {cliente[1]}"

            lbl_panel_fiado.value = f"🧾 Fiado: #{id_fiado}"

            lbl_panel_saldo.value = f"💰 Saldo pendiente: ${saldo:.2f}"

            print(lbl_panel_cliente.value)
            print(lbl_panel_fiado.value)
            print(lbl_panel_saldo.value)

            txt_saldo.value = f"Saldo: ${saldo:.2f}"

            actualizar_historial(id_fiado)

            page.update()

    def archivar(id_fiado):

            archivar_fiado(id_fiado)

            dlg = ft.AlertDialog(
                title=ft.Text("Correcto"),
                content=ft.Text("El fiado fue archivado."),
            )

            page.open(dlg)

            mostrar_datos(None)

            page.update()

    def actualizar_historial(id_fiado):

            historial.controls.clear()

            abonos = obtener_abonos(id_fiado)

            # Encabezado
            historial.controls.append(
                ft.Row(
                    controls=[
                        ft.Text("Fecha", width=220, weight=ft.FontWeight.BOLD),
                        ft.Text("Cantidad", weight=ft.FontWeight.BOLD),
                    ]
                )
            )

            historial.controls.append(ft.Divider())

            # Filas
            for fecha, cantidad in abonos:

                historial.controls.append(

                    ft.Container(

                        content=ft.Row(

                            controls=[

                                ft.Text(
                                    fecha,
                                    width=220,
                                ),

                                ft.Text(
                                    f"${cantidad:.2f}",
                                    width=100,
                                ),

                            ],

                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,

                        ),

                        padding=8,

                        border=ft.border.only(

                            bottom=ft.BorderSide(
                                1,
                        ft.colors.GREY_300,
                    )

                ),

            )

        )

            page.update()

    def registrar_abono(e):

            nonlocal fiado_seleccionado

            if fiado_seleccionado is None:
                return

            if txt_abono.value == "":
                return

            cantidad = float(txt_abono.value)

            saldo = saldo_fiado(fiado_seleccionado)

            if saldo <= 0:

                dlg = ft.AlertDialog(
                    title=ft.Text("Fiado liquidado"),
                    content=ft.Text(
                        "Este fiado ya no tiene saldo pendiente."
                    ),
                )

                page.open(dlg)

                return

            print("----------------")
            print("Fiado seleccionado:", fiado_seleccionado)
            print("Cantidad:", cantidad)
            print("Saldo:", saldo)
            print("Comparación:", cantidad > saldo) 

            if cantidad > saldo:

                dlg = ft.AlertDialog(
                    title=ft.Text("Error"),
                    content=ft.Text("El abono no puede ser mayor al saldo disponible."),
                )

                page.open(dlg)

                return

            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            resultado = guardar_abono(
            fiado_seleccionado,
            fecha,
            cantidad,
        )

            if not resultado:

                dlg = ft.AlertDialog(
                    title=ft.Text("Error"),
                    content=ft.Text("No fue posible registrar el abono."),
                )

                page.open(dlg)

                return

            fiado = obtener_fiado(fiado_seleccionado)

            txt_total.value = f"Total: ${fiado[3]:.2f}"

            abonado = total_abonado(fiado_seleccionado)

            txt_abonado.value = f"Abonado: ${abonado:.2f}"

            saldo = saldo_fiado(fiado_seleccionado)

            txt_saldo.value = f"Saldo: ${saldo:.2f}"

            actualizar_historial(fiado_seleccionado)

            txt_abono.value = ""

            dlg = ft.AlertDialog(
                title=ft.Text("Correcto"),
                content=ft.Text("El abono se registró correctamente."),
            )

            page.open(dlg)

            mostrar_datos(None)

            page.update()

            ft.ElevatedButton(
                "💰 Registrar Abono",
                on_click=registrar_abono,
            ),

    dd_fiado = ft.Dropdown(
            label="Seleccione un cliente",
            width=500,
            options=opciones,
            on_change=mostrar_datos,
        )

    def cambiar_filtro(e):

            nonlocal filtro_actual

            if e.control.selected_index == 0:
                filtro_actual = "PENDIENTES"

            elif e.control.selected_index == 1:
                filtro_actual = "TODOS"

            else:
                filtro_actual = "ARCHIVADOS"

            mostrar_datos(None)


    tabs_filtro = ft.Tabs(

            selected_index=0,

            on_change=cambiar_filtro,

            tabs=[

                ft.Tab(text="Pendientes"),

                ft.Tab(text="Todos"),

                ft.Tab(text="Archivados"),

            ],
        )

    panel_abono = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "📋 Panel de Abono",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Divider(),

                lbl_panel_cliente,

                lbl_panel_fiado,

                lbl_panel_saldo,

                ft.Divider(),

                txt_abono,

                ft.Container(height=10),

                ft.ElevatedButton(
                    "💰 Registrar Abono",
                    on_click=registrar_abono,
                    width=220,
                ),
            ],
            spacing=10,
        ),
        width=340,
        padding=20,
        border=ft.border.all(1, ft.colors.GREY_400),
        border_radius=12,
    )

    print("LLEGUE AL RETURN")

    return ft.View(
            "/abonos",
            scroll=ft.ScrollMode.AUTO,
            controls=[
                ft.Text(
                    "REGISTRO DE ABONOS",
                    size=30,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Divider(),

                txt_buscar,

                lista_clientes,

                ft.Container(height=10),

                ft.Container(

                    content=dd_fiado,

                    visible=False,

                ),

                tabs_filtro,

                ft.Divider(),
           
                tabla_fiados,
 
                ft.Divider(),

                txt_cliente,
                txt_total,
                txt_abonado,
                txt_saldo,

                ft.Divider(),

                panel_abono,

                ft.Text(
                    "Historial de Abonos",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Container(
                    content=historial,
                    height=250,
                    border=ft.border.all(1, ft.colors.GREY_400),
                    padding=10,
                ),

                ft.Divider(),

                ft.ElevatedButton(
                    "⬅ Regresar",
                    on_click=lambda e: page.go("/"),
                ),
            ],
        )