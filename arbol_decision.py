import json

from nodo import Nodo


class ArbolDecision:

    def __init__(self):

        with open("arbol.json", "r", encoding="utf-8") as archivo:

            datos = json.load(archivo)

        self.raiz = self.construir_arbol(datos)

    def construir_arbol(self, datos):

        # Nodo hoja
        if "resultado" in datos:

            return Nodo(
                resultado=datos["resultado"]
            )

        # Nodo pregunta
        nodo = Nodo(
            pregunta=datos["pregunta"]
        )

        # Recorrer opciones
        for respuesta, siguiente in datos["opciones"].items():

            nodo.agregar_opcion(
                respuesta,
                self.construir_arbol(siguiente)
            )

        return nodo