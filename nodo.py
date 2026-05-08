class Nodo:

    def __init__(self, pregunta=None, resultado=None):
        self.pregunta = pregunta
        self.resultado = resultado
        self.opciones = {}

    def agregar_opcion(self, respuesta, siguiente):
        self.opciones[respuesta] = siguiente

    def es_hoja(self):
        return self.resultado is not None