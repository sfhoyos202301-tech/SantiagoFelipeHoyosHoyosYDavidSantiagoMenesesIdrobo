from groq import Groq


class GrokService:

    def __init__(self):

        self.client = Groq(
            api_key="Colocar la llave de grok ya que la nuestra no deja con github"
        )

    def explicar_cultivo(self, cultivo):

        prompt = f"""
        Explica el cultivo de {cultivo}.

        Incluye:
        - clima ideal
        - tipo de suelo
        - cuidados básicos
        - rentabilidad

        Responde de forma clara y breve.
        """

        try:

            completion = self.client.chat.completions.create(

                model="llama-3.3-70b-versatile",

                messages=[

                    {
                        "role": "system",
                        "content": "Eres un experto en agricultura."
                    },

                    {
                        "role": "user",
                        "content": prompt
                    }

                ],

                temperature=0.5
            )

            return completion.choices[0].message.content

        except Exception as e:

            return f"Error con IA: {e}"