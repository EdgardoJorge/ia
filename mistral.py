# Author: Huaricapcha Berrocal Edgardo Jorge
from dotenv import load_dotenv
import os
import time
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential
load_dotenv()
api_key = os.getenv("API_KEY")

endpoint = "https://models.github.ai/inference"
model = "mistral-ai/mistral-medium-2505"

while True:
    pregunta = input(">>>> ")
    client = ChatCompletionsClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(api_key),
    )

    tiempo_inicio = time.time()
    response = client.complete(
        messages=[
            SystemMessage("You are a helpful assistant."),
            UserMessage(pregunta),
        ],
        temperature=1.0,
        top_p=1.0,
        max_tokens=1000,
        model=model
    )
    tiempo_final = time.time()
    tiempo_respuesta = tiempo_final - tiempo_inicio

    print(response.choices[0].message.content)
    print(f"\n⏱️ Tiempo de respuesta: {tiempo_respuesta:.2f} segundos")
    
    continuar = input("\n¿Deseas continuar con el chat? (s/n): ").lower()
    if continuar != 's':
        break

