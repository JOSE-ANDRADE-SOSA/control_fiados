import flet as ft

from app.views import main
from app.database import crear_tablas


crear_tablas()

ft.app(target=main)