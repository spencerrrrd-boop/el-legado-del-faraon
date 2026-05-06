import reflex as rx
import random


CARTAS = [
    {
        "nombre": "El Dragón Alado de Ra",
        "tipo": "Dios Egipcio",
        "descripcion": "La criatura divina que encarna el sol. Su poder no tiene límites.",
        "ataque": 4000,
        "defensa": 4000,
        "color": "gold",
        "imagen": "/ra.png",
    },
    {
        "nombre": "Mago Oscuro",
        "tipo": "Lanzador de Hechizos",
        "descripcion": "El as en la manga de Yugi. Maestro supremo de la magia.",
        "ataque": 2500,
        "defensa": 2100,
        "color": "purple",
        "imagen": "/mago_oscuro.png",
    },
    {
        "nombre": "Dragón de Ojos Azules",
        "tipo": "Dragón",
        "descripcion": "El dragón más poderoso conocido. Símbolo del poder de Kaiba.",
        "ataque": 3000,
        "defensa": 2500,
        "color": "blue",
        "imagen": "/ojos_azules.png",
    },
    {
        "nombre": "Dragón de Ojos Rojos",
        "tipo": "Dragón",
        "descripcion": "Un dragón oscuro de potencial ilimitado. El orgullo de Joey Wheeler.",
        "ataque": 2400,
        "defensa": 2000,
        "color": "red",
        "imagen": "/ojos_rojos.png",
    },
    {
        "nombre": "Maga Oscura",
        "tipo": "Lanzadora de Hechizos",
        "descripcion": "La contraparte femenina del Mago Oscuro. Domina la magia del caos.",
        "ataque": 2000,
        "defensa": 1700,
        "color": "pink",
        "imagen": "/maga_oscura.png",
    },
    {
        "nombre": "Kuriboh",
        "tipo": "Fiend",
        "descripcion": "La carta más subestimada del duelo. Pero en manos del Faraón, es invencible.",
        "ataque": 300,
        "defensa": 200,
        "color": "orange",
        "imagen": "/kuriboh.png",
    },
]


class State(rx.State):
    carta_nombre: str = "???"
    carta_tipo: str = "???"
    carta_desc: str = "Presiona el botón para invocar una carta"
    carta_atk: int = 0
    carta_def: int = 0
    carta_color: str = "gray"
    carta_imagen: str = ""
    life_points: int = 8000
    invocaciones: int = 0
    mensaje: str = "¡Es hora del duelo!"
    mostrar_carta: bool = False

    def invocar_carta(self):
        carta = random.choice(CARTAS)
        self.carta_nombre = carta["nombre"]
        self.carta_tipo = carta["tipo"]
        self.carta_desc = carta["descripcion"]
        self.carta_atk = carta["ataque"]
        self.carta_def = carta["defensa"]
        self.carta_color = carta["color"]
        self.carta_imagen = carta["imagen"]
        self.invocaciones += 1
        self.mostrar_carta = True
        costo = random.randint(100, 500)
        self.life_points = max(0, self.life_points - costo)
        if self.life_points == 0:
            self.mensaje = "💀 ¡Puntos de vida agotados! Game Over..."
        else:
            self.mensaje = f"⚡ ¡{carta['nombre']} invocado en batalla!"


def index():
    return rx.box(
        rx.vstack(
            # Título
            rx.heading(
                "El Legado del Faraón",
                size="9",
                color="gold",
                text_align="center",
            ),
            rx.text(
                "El antiguo faraón despierta. ¡Es hora del duelo!",
                color="gray",
                size="4",
                text_align="center",
            ),

            # Puntos de vida e invocaciones
            rx.hstack(
                rx.box(
                    rx.text(
                        f"♥ LP: {State.life_points}",
                        color="white",
                        font_weight="bold",
                        font_size="1em",
                    ),
                    background="green",
                    padding="8px 16px",
                    border_radius="8px",
                ),
                rx.box(
                    rx.text(
                        f"Invocaciones: {State.invocaciones}",
                        color="white",
                        font_weight="bold",
                        font_size="1em",
                    ),
                    background="purple",
                    padding="8px 16px",
                    border_radius="8px",
                ),
                spacing="4",
            ),

            # Mensaje
            rx.text(
                State.mensaje,
                color="yellow",
                font_size="1.2em",
                font_weight="bold",
                text_align="center",
            ),

            # Carta
            rx.cond(
                State.mostrar_carta,
                rx.box(
                    rx.vstack(
                        rx.image(
                            src=State.carta_imagen,
                            width="200px",
                            height="280px",
                            object_fit="cover",
                            border_radius="8px",
                        ),
                        rx.text(
                            State.carta_nombre,
                            font_size="1.4em",
                            font_weight="bold",
                            color=State.carta_color,
                        ),
                        rx.box(
                            rx.text(
                                State.carta_tipo,
                                color="white",
                                font_weight="bold",
                                font_size="0.9em",
                            ),
                            background="purple",
                            padding="4px 12px",
                            border_radius="6px",
                        ),
                        rx.text(
                            State.carta_desc,
                            text_align="center",
                            color="gray",
                            size="3",
                        ),
                        rx.hstack(
                            rx.box(
                                rx.text(f"ATK: {State.carta_atk}", color="white", font_weight="bold"),
                                background="red",
                                padding="4px 12px",
                                border_radius="6px",
                            ),
                            rx.box(
                                rx.text(f"DEF: {State.carta_def}", color="white", font_weight="bold"),
                                background="blue",
                                padding="4px 12px",
                                border_radius="6px",
                            ),
                            spacing="3",
                        ),
                        spacing="3",
                        align="center",
                    ),
                    background="rgba(255,255,255,0.05)",
                    border="2px solid gold",
                    border_radius="15px",
                    padding="30px",
                    width="320px",
                ),
                rx.box(
                    rx.text("🃏", font_size="80px"),
                    rx.text("Invoca tu primera carta", color="gray"),
                    text_align="center",
                ),
            ),

            # Botón
            rx.button(
                "⚡ ¡INVOCAR CARTA! ⚡",
                on_click=State.invocar_carta,
                size="4",
                color_scheme="yellow",
                font_size="1.1em",
            ),

            rx.text(
                "© Duel Monsters - Atem el Faraón",
                color="gray",
                size="2",
            ),

            spacing="6",
            align="center",
            padding="40px",
        ),
        background="linear-gradient(135deg, #0a0a0a 0%, #1a0a2e 50%, #0a0a0a 100%)",
        min_height="100vh",
        width="100%",
    )


app = rx.App()
app.add_page(index, title="El Legado del Faraón | Yu-Gi-Oh!")