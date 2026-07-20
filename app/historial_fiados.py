import flet as ft
from app.database import (
    obtener_fiados,
    obtener_detalle_fiado,
    obtener_historial_abonos,
    obtener_fiado,
    total_abonado,
    saldo_fiado,
)


def vista_historial_fiados(page: ft.Page):

    tabla = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("ID")),
            ft.DataColumn(ft.Text("Cliente")),
            ft.DataColumn(ft.Text("Fecha")),
            ft.DataColumn(ft.Text("Total")),
            ft.DataColumn(ft.Text("Estado")),
            ft.DataColumn(ft.Text("Detalle")),
        ],
        rows=[],
    )

    def ver_detalle(fiado_id):

        detalle = obtener_detalle_fiado(fiado_id)

        contenido = []

        contenido.append(
            ft.Text(
                f"FIADO No. {fiado_id}",
                size=22,
                weight=ft.FontWeight.BOLD,
            )
        )

        contenido.append(ft.Divider())

        for p in detalle:

            contenido.append(
                ft.Text(
                    f"{p[0]}   {p[1]}   Cant: {p[2]}   "
                    f"Precio: ${p[3]:.2f}   "
                    f"Subtotal: ${p[4]:.2f}"
                )
            )

        page.dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Detalle del Fiado"),
            content=ft.Column(
                controls=contenido,
                tight=True,
                scroll=ft.ScrollMode.AUTO,
            ),
            actions=[
                ft.TextButton(
                    "Cerrar",
                    on_click=lambda e: cerrar_dialogo(),
                )
            ],
        )

        page.dialog.open = True
        page.update()

    def ver_abonos(fiado_id):

        historial = obtener_historial_abonos(fiado_id)
        
        fiado = obtener_fiado(fiado_id)

        abonado = total_abonado(fiado_id)

        saldo = saldo_fiado(fiado_id)

        contenido = []

        contenido.append(
            ft.Text(
                f"ABONOS DEL FIADO No. {fiado_id}",
                size=22,
                weight=ft.FontWeight.BOLD,
            )
        )

        contenido.append(ft.Divider())

        if len(historial) == 0:

            contenido.append(
                ft.Text("Este fiado todavía no tiene abonos.")
            )

        else:

            for h in historial:

                contenido.append(
                    ft.Text(
                        f"Fecha: {h[0]}      Abono: ${h[1]:.2f}"
                    )
                )

            contenido.append(ft.Divider())

            contenido.append(
                ft.Text(
                    f"Total del fiado: ${fiado[3]:.2f}",
                    weight=ft.FontWeight.BOLD,
                )
            )

            contenido.append(
                ft.Text(
                    f"Total abonado: ${abonado:.2f}",
                    weight=ft.FontWeight.BOLD,
                )
            )

            contenido.append(
                ft.Text(
                    f"Saldo pendiente: ${saldo:.2f}",
                    weight=ft.FontWeight.BOLD,
                    color="blue",
                )
            )

        page.dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Historial de Abonos"),
            content=ft.Column(
                controls=contenido,
                tight=True,
                scroll=ft.ScrollMode.AUTO,
            ),
            actions=[
                ft.TextButton(
                    "Cerrar",
                    on_click=lambda e: cerrar_dialogo(),
                )
            ],
        )

        page.dialog.open = True
        page.update()

    def cerrar_dialogo():

        page.dialog.open = False
        page.update()

    def cargar_fiados():

        tabla.rows.clear()

        for f in obtener_fiados():

            tabla.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(f[0]))),
                        ft.DataCell(ft.Text(f[1])),
                        ft.DataCell(ft.Text(f[2])),
                        ft.DataCell(ft.Text(f"${f[3]:.2f}")),

                        ft.DataCell(
                            ft.Text(
                                "🟢 PAGADO" if f[4] == "PAGADO" else "🔴 PENDIENTE",
                                color="green" if f[4] == "PAGADO" else "red",
                                weight=ft.FontWeight.BOLD,
                            )
                        ),

                        ft.DataCell(
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.IconButton(
                                        icon=ft.icons.VISIBILITY,
                                        tooltip="Ver detalle",
                                        on_click=lambda e, id_fiado=f[0]: ver_detalle(id_fiado),
                                    ),

                                    ft.ElevatedButton(
                                        "Abonos",
                                        on_click=lambda e, id_fiado=f[0]: ver_abonos(id_fiado),
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            )

        page.update()

    cargar_fiados()

    return ft.View(
        "/historial",
        controls=[
            ft.Text(
                "HISTORIAL DE FIADOS",
                size=30,
                weight=ft.FontWeight.BOLD,
            ),

            ft.Divider(),

            tabla,

            ft.Divider(),

            ft.ElevatedButton(
                "⬅ Regresar",
                on_click=lambda e: page.go("/")
            ),
        ],
    )