import tkinter as tk
from tkinter import ttk

import threading

from arbol_decision import ArbolDecision
from grok_service import GrokService


# ─────────────────────────────────────────
# COLORES
# ─────────────────────────────────────────

BG = "#0d1f0f"
BG2 = "#152918"
BG3 = "#1c3520"

ACCENT = "#4a8236"
ACCENT_L = "#6daa52"

TEXT = "#d4e8c2"
TEXT_MUTE = "#4a7040"

BORDER = "#2a4a28"

WHITE = "#ffffff"


# ─────────────────────────────────────────
# FUENTES
# ─────────────────────────────────────────

FONT_TITLE = ("Georgia", 22, "bold")
FONT_Q = ("Georgia", 16)
FONT_BTN = ("Helvetica", 12)
FONT_SMALL = ("Helvetica", 10)
FONT_BODY = ("Helvetica", 11)


# ─────────────────────────────────────────
# ICONOS
# ─────────────────────────────────────────

ICONS = {

    "PAPA": "🥔",
    "QUINUA": "🌾",
    "FRESA": "🍓",
    "CAFÉ": "☕",
    "CÍTRICOS": "🍋",
    "TOMATE": "🍅",
    "MANGO": "🥭",
    "CACAO": "🍫"

}


# ─────────────────────────────────────────
# APP
# ─────────────────────────────────────────

class AgroApp(tk.Tk):

    def __init__(self):

        super().__init__()

        self.title("AgroDecide")

        self.geometry("680x640")

        self.configure(bg=BG)

        self.resizable(False, False)

        self.arbol = ArbolDecision()

        self.ia = GrokService()

        self.actual = self.arbol.raiz

        self.trail = []

        self.build_ui()

        self.render()

    # ─────────────────────────────────────

    def build_ui(self):

        header = tk.Frame(self, bg=BG)

        header.pack(fill="x", pady=14)

        tk.Label(
            header,
            text="🌿 AgroDecide",
            font=FONT_TITLE,
            bg=BG,
            fg=TEXT
        ).pack()

        tk.Label(
            header,
            text="Sistema experto agrícola",
            font=FONT_SMALL,
            bg=BG,
            fg=TEXT_MUTE
        ).pack()

        self.progress = ttk.Progressbar(
            self,
            orient="horizontal",
            length=620,
            mode="determinate"
        )

        self.progress.pack(pady=10)

        self.container = tk.Frame(
            self,
            bg=BG
        )

        self.container.pack(
            fill="both",
            expand=True
        )

    # ─────────────────────────────────────

    def clear(self):

        for widget in self.container.winfo_children():

            widget.destroy()

    # ─────────────────────────────────────

    def render(self):

        self.clear()

        if self.actual.es_hoja():

            self.render_resultado()

        else:

            self.render_pregunta()

    # ─────────────────────────────────────

    def render_pregunta(self):

        card = tk.Frame(
            self.container,
            bg=BG2,
            padx=25,
            pady=25,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.pack(
            fill="x",
            padx=30,
            pady=30
        )

        tk.Label(
            card,
            text=self.actual.pregunta,
            font=FONT_Q,
            bg=BG2,
            fg=TEXT,
            wraplength=550,
            justify="left"
        ).pack(anchor="w")

        botones = tk.Frame(
            self.container,
            bg=BG
        )

        botones.pack(
            fill="x",
            padx=30
        )

        for opcion in self.actual.opciones:

            btn = tk.Button(

                botones,

                text=opcion.capitalize(),

                font=FONT_BTN,

                bg=BG3,

                fg=TEXT,

                activebackground=ACCENT,

                activeforeground=WHITE,

                relief="flat",

                padx=14,

                pady=10,

                cursor="hand2",

                command=lambda op=opcion: self.seleccionar(op)

            )

            btn.pack(
                fill="x",
                pady=6
            )

    # ─────────────────────────────────────
    def seleccionar(self, opcion):

        self.trail.append(
            (self.actual.pregunta, opcion)
        )

    # actualizar barra de progreso
        self.progress["value"] = len(self.trail) * 6

        self.actual = self.actual.opciones[opcion]

        self.render()

    # ─────────────────────────────────────

    def render_resultado(self):

        cultivo = self.actual.resultado.replace(
            "Cultivar ",
            ""
        )

        icono = ICONS.get(cultivo, "🌱")

        card = tk.Frame(
            self.container,
            bg=BG2,
            padx=30,
            pady=30,
            highlightbackground=ACCENT,
            highlightthickness=1
        )

        card.pack(
            fill="x",
            padx=30,
            pady=30
        )

        tk.Label(
            card,
            text=icono,
            font=("Helvetica", 48),
            bg=BG2
        ).pack()

        tk.Label(
            card,
            text="CULTIVO RECOMENDADO",
            font=FONT_SMALL,
            bg=BG2,
            fg=TEXT_MUTE
        ).pack()

        tk.Label(
            card,
            text=cultivo,
            font=("Georgia", 28, "bold"),
            bg=BG2,
            fg=TEXT
        ).pack(pady=10)

        btn_ia = tk.Button(

            card,

            text="Explicación con IA",

            font=FONT_BTN,

            bg=ACCENT,

            fg=WHITE,

            relief="flat",

            padx=18,

            pady=10,

            cursor="hand2",

            command=lambda: self.consultar_ia(cultivo)

        )

        btn_ia.pack(pady=10)

        btn_restart = tk.Button(

            card,

            text="Nueva consulta",

            font=FONT_BTN,

            bg=BG3,

            fg=TEXT,

            relief="flat",

            padx=18,

            pady=10,

            cursor="hand2",

            command=self.reiniciar

        )

        btn_restart.pack()

        self.texto_ia = tk.Text(

            self.container,

            bg=BG2,

            fg=TEXT,

            font=FONT_BODY,

            relief="flat",

            padx=20,

            pady=20,

            wrap="word",

            height=12

        )

        self.texto_ia.pack(
            fill="both",
            padx=30,
            pady=(0, 30)
        )

        self.texto_ia.insert(
            "end",
            "Pulsa el botón para consultar la IA."
        )

    # ─────────────────────────────────────

    def consultar_ia(self, cultivo):

        self.texto_ia.delete("1.0", "end")

        self.texto_ia.insert(
            "end",
            "Consultando IA..."
        )

        def tarea():

            respuesta = self.ia.explicar_cultivo(cultivo)

            self.after(
                0,
                lambda: self.mostrar_respuesta(respuesta)
            )

        threading.Thread(
            target=tarea,
            daemon=True
        ).start()

    # ─────────────────────────────────────

    def mostrar_respuesta(self, texto):

        self.texto_ia.delete("1.0", "end")

        self.texto_ia.insert(
            "end",
            texto
        )

    # ─────────────────────────────────────

    def reiniciar(self):

        self.actual = self.arbol.raiz

        self.trail = []

        self.render()


# ─────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────

if __name__ == "__main__":

    app = AgroApp()

    app.mainloop()