import flet as ft

from app.database import (
    contar_clientes,
    contar_productos,
    contar_fiados_pendientes,
    total_fiados_pendientes,
)

def vista_reportes(page: ft.Page):

    total_clientes = contar_clientes()
    total_productos = contar_productos()
    total_fiados = contar_fiados_pendientes()
    saldo_pendiente = total_fiados_pendientes()

    tarjeta_clientes = ft.Card(
        content=ft.Container(
            content=ft.Column(
                [
                    ft.Text("👥 CLIENTES", size=18, weight=ft.FontWeight.BOLD),
                    ft.Text(str(total_clientes), size=34, weight=ft.FontWeight.BOLD),
                    ft.Text("Clientes registrados"),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=20,
            width=220,
            height=140,
        )
    )
    
    tarjeta_productos = ft.Card(
        content=ft.Container(
            content=ft.Column(
                [
                    ft.Text("📦 PRODUCTOS", size=18, weight=ft.FontWeight.BOLD),
                    ft.Text(str(total_productos), size=34, weight=ft.FontWeight.BOLD),
                    ft.Text("Productos registrados"),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=20,
            width=220,
            height=140,
        )
    )    
    
    tarjeta_fiados = ft.Card(
        content=ft.Container(
            content=ft.Column(
                [
                    ft.Text("🧾 FIADOS", size=18, weight=ft.FontWeight.BOLD),
                    ft.Text(str(total_fiados), size=34, weight=ft.FontWeight.BOLD),
                    ft.Text("Fiados pendientes"),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=20,
            width=220,
            height=140,
        )
    )   
    
    tarjeta_cobrar = ft.Card(
        content=ft.Container(
                content=ft.Column(
                    [
                        ft.Text("💰 POR COBRAR", size=18, weight=ft.FontWeight.BOLD),
                        ft.Text(f"${saldo_pendiente:,.2f}", size=30, weight=ft.FontWeight.BOLD),
                        ft.Text("Saldo pendiente"),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                padding=20,
                width=220,
                height=140,
            )
        )     

    return ft.View(
        "/reportes",
        controls=[
            ft.Text(
                "REPORTES",
                size=30,
                weight=ft.FontWeight.BOLD,
            ),

            ft.Divider(),

            ft.Row(
                controls=[
                    tarjeta_clientes,
                    tarjeta_productos,
                    tarjeta_fiados,
                    tarjeta_cobrar,
                ],
                wrap=True,
                spacing=20,
            ),

            ft.Divider(),

            ft.ElevatedButton(
                "⬅ Regresar",
                on_click=lambda e: page.go("/")
            ),
        ],
    )
    