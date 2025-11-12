# Author: Huaricapcha Berrocal Edgardo Jorge
from dotenv import load_dotenv
from openai import OpenAI
import os
import time


load_dotenv()
api_key = os.getenv("API_KEY")

endpoint = "https://models.github.ai/inference"
model = "openai/gpt-4.1"

client = OpenAI(
    base_url=endpoint,
    api_key=api_key,
)
while True:
    pregunta = input(">>>> ")

    tiempo_inicio = time.time()
    response = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "Eres un asistente con un conocimiento extenso en linux relacionado con comandos de terminal y su uso.",
            },
            {
                "role": "user",
                "content": pregunta,
            }
        ],
        model=model
    )
    tiempo_final = time.time()
    tiempo_respuesta = tiempo_final - tiempo_inicio

    print(response.choices[0].message.content)
    print(f"\n⏱️ Tiempo de respuesta: {tiempo_respuesta:.2f} segundos")
    
    continuar = input("\n¿Deseas continuar con el chat? (s/n): ").lower()
    if continuar != 's':
        break