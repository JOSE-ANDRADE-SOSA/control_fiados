import flet as ft

# ========= COLORES =========

COLOR_PRINCIPAL = "#1565C0"
COLOR_SECUNDARIO = "#1976D2"
COLOR_FONDO = "#F5F7FA"
COLOR_BLANCO = "white"
COLOR_TEXTO = "#212121"

# ========= TÍTULOS =========

TITULO = 34
SUBTITULO = 24
TEXTO = 16

# ========= BOTONES =========

BOTON_ANCHO = 250
BOTON_ALTO = 52
# Compatibilidad
ANCHO_BOTON = BOTON_ANCHO
ALTO_BOTON = BOTON_ALTO
RADIO = 12

ESTILO_BOTON = ft.ButtonStyle(
    shape=ft.RoundedRectangleBorder(radius=RADIO),
    padding=20,
)

# ========= CAMPOS =========

CAMPO_ANCHO = 400
CAMPO_ALTURA = 50

# ========= TABLAS =========

ALTURA_TABLA = 350