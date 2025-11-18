import flet as ft
import math
from datetime import datetime

class DigitalFootprintApp:
    def __init__(self):
        self.total_co2 = 0
        self.activities_log = []
        self.selected_activity_index = 0

        # Datos de consumo energético (Wh y CO2 en gramos)
        self.activities_data = {
            "streaming_1h": {"name": "Streaming 1 hora", "energy": 36, "co2": 14.4, "icon": "🎬", "color": "#FF6B6B", "key": "1"},
            "videojuego_1h": {"name": "Videojuego 1 hora", "energy": 150, "co2": 60, "icon": "🎮", "color": "#4ECDC4", "key": "2"},
            "ia_consulta": {"name": "Consulta IA (ChatGPT)", "energy": 0.3, "co2": 0.12, "icon": "🤖", "color": "#95E1D3", "key": "3"},
            "email": {"name": "Enviar email con adjunto", "energy": 19, "co2": 7.6, "icon": "📧", "color": "#F38181", "key": "4"},
            "videollamada_1h": {"name": "Videollamada 1 hora", "energy": 150, "co2": 60, "icon": "📹", "color": "#AA96DA", "key": "5"},
            "mineria_btc": {"name": "Minar Bitcoin 1 min", "energy": 1800, "co2": 720, "icon": "₿", "color": "#FCBAD3", "key": "6"},
            "redes_sociales": {"name": "Redes sociales 1 hora", "energy": 12, "co2": 4.8, "icon": "📱", "color": "#A8D8EA", "key": "7"},
            "cloud_storage": {"name": "Subir 1GB a la nube", "energy": 7, "co2": 2.8, "icon": "☁️", "color": "#FFD93D", "key": "8"},
        }

    def main(self, page: ft.Page):
        page.title = "🌱 La Energía Digital y la Huella Tecnológica"
        page.theme_mode = ft.ThemeMode.DARK
        page.padding = 0
        page.bgcolor = "#0A0E27"
        page.scroll = "adaptive"

        # Contador global animado
        self.global_counter = ft.Text(
            "0 kg CO₂",
            size=48,
            weight=ft.FontWeight.BOLD,
            color="#00FF88",
            text_align=ft.TextAlign.CENTER,
        )

        self.trees_needed = ft.Text(
            "🌳 0 árboles necesarios",
            size=20,
            color="#FFD93D",
            text_align=ft.TextAlign.CENTER,
        )

        # Contenedor de actividades
        self.activities_container = ft.Column(
            spacing=10,
            scroll="adaptive",
            height=300,
        )

        # Gráfico de barras
        self.chart_container = ft.Container(
            content=ft.Text("Selecciona actividades para ver el impacto",
                          size=16, color="#888", italic=True),
            padding=20,
            alignment=ft.alignment.center,
        )

        # Crear botones de actividades
        self.activity_buttons = []
        self.activity_keys = list(self.activities_data.keys())

        for key, data in self.activities_data.items():
            btn = self.create_activity_button(page, key, data)
            self.activity_buttons.append(btn)

        # Comparador visual
        self.comparison_text = ft.Text(
            "Equivale a...",
            size=18,
            color="#FFD93D",
            text_align=ft.TextAlign.CENTER,
        )

        # Instrucciones Makey Makey
        makey_instructions = ft.Container(
            content=ft.Column([
                ft.Text("🎮 CONTROLES MAKEY MAKEY", size=18, weight=ft.FontWeight.BOLD, color="#00FF88"),
                ft.Text("Teclas 1-8: Seleccionar actividades directamente", size=12, color="#FFF"),
                ft.Text("Espacio/Click: Limpiar registro", size=12, color="#FFF"),
            ]),
            bgcolor="#2A1F3A",
            padding=15,
            border_radius=10,
            margin=10,
        )

        # Configurar eventos de teclado para Makey Makey
        def on_keyboard(e: ft.KeyboardEvent):
            if e.key in ["1", "2", "3", "4", "5", "6", "7", "8"]:
                index = int(e.key) - 1
                if index < len(self.activity_keys):
                    key = self.activity_keys[index]
                    data = self.activities_data[key]
                    self.add_activity(page, key, data)
            elif e.key == " " or e.key == "Space":
                self.clear_activities(page)

        page.on_keyboard_event = on_keyboard

        # Layout principal
        page.add(
            ft.Container(
                content=ft.Column([
                    # Header
                    ft.Container(
                        content=ft.Column([
                            ft.Text(
                                "🌱 LA ENERGÍA DIGITAL",
                                size=40,
                                weight=ft.FontWeight.BOLD,
                                color="#00FF88",
                                text_align=ft.TextAlign.CENTER,
                            ),
                            ft.Text(
                                "Y LA HUELLA TECNOLÓGICA",
                                size=28,
                                weight=ft.FontWeight.BOLD,
                                color="#FFD93D",
                                text_align=ft.TextAlign.CENTER,
                            ),
                            ft.Divider(height=20, color="#00FF88"),
                        ]),
                        padding=20,
                        bgcolor="#1A1F3A",
                    ),

                    # Instrucciones Makey Makey
                    makey_instructions,

                    # Contador global
                    ft.Container(
                        content=ft.Column([
                            ft.Text(
                                "HUELLA DE CARBONO ACUMULADA",
                                size=20,
                                color="#888",
                                text_align=ft.TextAlign.CENTER,
                            ),
                            self.global_counter,
                            self.trees_needed,
                            self.comparison_text,
                        ]),
                        padding=20,
                        bgcolor="#0F1729",
                        border_radius=15,
                        margin=10,
                    ),

                    # Selector de actividades
                    ft.Container(
                        content=ft.Column([
                            ft.Text(
                                "🎯 SELECCIONA TUS ACTIVIDADES DIGITALES",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                color="#00FF88",
                            ),
                            ft.Container(
                                content=ft.Row(
                                    self.activity_buttons[:4],
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    wrap=True,
                                ),
                                padding=10,
                            ),
                            ft.Container(
                                content=ft.Row(
                                    self.activity_buttons[4:],
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    wrap=True,
                                ),
                                padding=10,
                            ),
                        ]),
                        padding=20,
                        bgcolor="#1A1F3A",
                        border_radius=15,
                        margin=10,
                    ),

                    # Gráfico
                    ft.Container(
                        content=ft.Column([
                            ft.Text(
                                "📊 IMPACTO COMPARATIVO",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                color="#00FF88",
                            ),
                            self.chart_container,
                        ]),
                        padding=20,
                        bgcolor="#1A1F3A",
                        border_radius=15,
                        margin=10,
                    ),

                    # Registro de actividades
                    ft.Container(
                        content=ft.Column([
                            ft.Text(
                                "📝 TU REGISTRO DE ACTIVIDADES",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                color="#00FF88",
                            ),
                            self.activities_container,
                            ft.ElevatedButton(
                                "🗑️ LIMPIAR REGISTRO (Presiona ESPACIO)",
                                on_click=lambda e: self.clear_activities(page),
                                bgcolor="#FF6B6B",
                                color="#FFF",
                                width=300,
                            ),
                        ]),
                        padding=20,
                        bgcolor="#1A1F3A",
                        border_radius=15,
                        margin=10,
                    ),

                    # Tips ecológicos - VERSIÓN CORREGIDA
                    ft.Container(
                        content=ft.Column([
                            ft.Text(
                                "🌿 TIPS PARA REDUCIR TU HUELLA DIGITAL",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                color="#00FF88",
                            ),
                            ft.Divider(height=10, color="transparent"),

                            # Tip 1
                            ft.Container(
                                content=ft.Row([
                                    ft.Text("💡", size=20),
                                    ft.Text("Reduce la calidad de streaming cuando no sea necesario",
                                           size=14, color="#FFFFFF", expand=True),
                                ]),
                                bgcolor="#1E3A5F",
                                padding=15,
                                border_radius=10,
                            ),

                            # Tip 2
                            ft.Container(
                                content=ft.Row([
                                    ft.Text("🌙", size=20),
                                    ft.Text("Activa el modo oscuro en tus dispositivos",
                                           size=14, color="#FFFFFF", expand=True),
                                ]),
                                bgcolor="#1E3A5F",
                                padding=15,
                                border_radius=10,
                            ),

                            # Tip 3
                            ft.Container(
                                content=ft.Row([
                                    ft.Text("📴", size=20),
                                    ft.Text("Desconecta dispositivos que no uses",
                                           size=14, color="#FFFFFF", expand=True),
                                ]),
                                bgcolor="#1E3A5F",
                                padding=15,
                                border_radius=10,
                            ),

                            # Tip 4
                            ft.Container(
                                content=ft.Row([
                                    ft.Text("♻️", size=20),
                                    ft.Text("Elimina emails antiguos y archivos innecesarios",
                                           size=14, color="#FFFFFF", expand=True),
                                ]),
                                bgcolor="#1E3A5F",
                                padding=15,
                                border_radius=10,
                            ),

                            # Tip 5
                            ft.Container(
                                content=ft.Row([
                                    ft.Text("🔋", size=20),
                                    ft.Text("Usa modo ahorro de energía",
                                           size=14, color="#FFFFFF", expand=True),
                                ]),
                                bgcolor="#1E3A5F",
                                padding=15,
                                border_radius=10,
                            ),

                            # Tip 6
                            ft.Container(
                                content=ft.Row([
                                    ft.Text("⏰", size=20),
                                    ft.Text("Programa descargas en horarios de menor demanda",
                                           size=14, color="#FFFFFF", expand=True),
                                ]),
                                bgcolor="#1E3A5F",
                                padding=15,
                                border_radius=10,
                            ),
                        ], spacing=10),
                        padding=20,
                        bgcolor="#1A1F3A",
                        border_radius=15,
                        margin=10,
                    ),

                    # Footer
                    ft.Container(
                        content=ft.Text(
                            "Museo de la Informática - Sala 6A\n"
                            "Cada acción digital tiene un costo energético. ¡Sé consciente!",
                            size=14,
                            color="#888",
                            text_align=ft.TextAlign.CENTER,
                        ),
                        padding=20,
                    ),
                ],
                spacing=0,
                scroll="adaptive",
                ),
                expand=True,
            )
        )

    def create_activity_button(self, page, key, data):
        return ft.Container(
            content=ft.Column([
                ft.Text(data["icon"], size=40),
                ft.Text(data["name"], size=12, text_align=ft.TextAlign.CENTER, color="#FFF", weight=ft.FontWeight.BOLD),
                ft.Text(f"{data['co2']}g CO₂", size=11, color="#FFD93D", weight=ft.FontWeight.BOLD),
                ft.Container(
                    content=ft.Text(f"Tecla {data['key']}", size=10, color="#00FF88"),
                    bgcolor="#000000",
                    padding=5,
                    border_radius=5,
                ),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
            bgcolor=data["color"],
            padding=15,
            border_radius=15,
            width=160,
            height=160,
            on_click=lambda e, k=key, d=data: self.add_activity(page, k, d),
            animate_scale=300,
            ink=True,
        )

    def add_activity(self, page, key, data):
        self.total_co2 += data["co2"]
        self.activities_log.append(data)

        # Actualizar contador
        self.global_counter.value = f"{self.total_co2/1000:.3f} kg CO₂"

        # Calcular árboles necesarios (1 árbol absorbe ~21kg CO2/año)
        trees = math.ceil(self.total_co2 / 21000)
        self.trees_needed.value = f"🌳 {trees} árbol{'es' if trees != 1 else ''} necesario{'s' if trees != 1 else ''} para compensar"

        # Comparaciones visuales
        comparisons = []
        if self.total_co2 > 100:
            bulbs = int(self.total_co2 / 50)
            comparisons.append(f"💡 {bulbs} bombilla{'s' if bulbs != 1 else ''} encendida{'s' if bulbs != 1 else ''} 1 hora")
        if self.total_co2 > 500:
            km = self.total_co2 / 120
            comparisons.append(f"🚗 {km:.1f} km en auto")
        if self.total_co2 > 1000:
            phones = int(self.total_co2 / 8)
            comparisons.append(f"📱 {phones} cargas completas de smartphone")

        self.comparison_text.value = "Equivale a: " + " | ".join(comparisons) if comparisons else "Sigue agregando actividades..."

        # Agregar al registro
        self.activities_container.controls.insert(0, ft.Container(
            content=ft.Row([
                ft.Text(data["icon"], size=30),
                ft.Column([
                    ft.Text(data["name"], size=14, weight=ft.FontWeight.BOLD, color="#FFF"),
                    ft.Text(f"⚡ {data['energy']} Wh | 🌍 {data['co2']}g CO₂", size=12, color="#FFD93D"),
                ], expand=True),
                ft.Text(datetime.now().strftime("%H:%M:%S"), size=12, color="#888"),
            ]),
            bgcolor=data["color"] + "40",
            padding=15,
            border_radius=10,
            animate_opacity=300,
        ))

        # Actualizar gráfico
        self.update_chart(page)

        page.update()

    def update_chart(self, page):
        if not self.activities_log:
            return

        # Agrupar por tipo de actividad
        activity_totals = {}
        for activity in self.activities_log:
            name = activity["name"]
            if name in activity_totals:
                activity_totals[name]["count"] += 1
                activity_totals[name]["co2"] += activity["co2"]
            else:
                activity_totals[name] = {
                    "count": 1,
                    "co2": activity["co2"],
                    "icon": activity["icon"],
                    "color": activity["color"]
                }

        # Crear barras
        max_co2 = max([data["co2"] for data in activity_totals.values()])
        bars = []

        for name, data in sorted(activity_totals.items(), key=lambda x: x[1]["co2"], reverse=True):
            bar_width = (data["co2"] / max_co2) * 400 if max_co2 > 0 else 0
            bars.append(
                ft.Container(
                    content=ft.Row([
                        ft.Text(data["icon"], size=20),
                        ft.Container(
                            content=ft.Text(f"{data['co2']:.1f}g", size=12, color="#FFF", weight=ft.FontWeight.BOLD),
                            bgcolor=data["color"],
                            width=bar_width,
                            height=30,
                            border_radius=5,
                            padding=5,
                            animate_size=800,
                        ),
                        ft.Text(f"x{data['count']}", size=12, color="#888"),
                    ]),
                    margin=5,
                )
            )

        self.chart_container.content = ft.Column(bars)
        page.update()

    def clear_activities(self, page):
        self.total_co2 = 0
        self.activities_log = []
        self.global_counter.value = "0 kg CO₂"
        self.trees_needed.value = "🌳 0 árboles necesarios"
        self.comparison_text.value = "Equivale a..."
        self.activities_container.controls.clear()
        self.chart_container.content = ft.Text(
            "Selecciona actividades para ver el impacto",
            size=16, color="#888", italic=True
        )
        page.update()

# Ejecutar la aplicación
if __name__ == "__main__":
    app = DigitalFootprintApp()
    ft.app(target=app.main)