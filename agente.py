import os 
from typing import Dict, List, Any
from dotenv import load_dotenv
from ollama import Client

load_dotenv()

LLM_ENDERECO: str = os.getenv("OLLAMA_LINK")
MODELO: str = os.getenv("MODELO")

client: Client = Client(host=LLM_ENDERECO, verify=False)

print(f"rodando no endereco: {LLM_ENDERECO} \nModelo: {MODELO}")

def perguntas_user():
    return "Diga apenas: OK"


def chat_ollama():
    input = perguntas_user()
    print("Enviando dados para LLM...")
    
    try:
        saida: Dict[str, Any] = client.chat(
            model=MODELO,
            messages=[
                {
                    "role":"system",
                    "content":"Você é um agente de teste."
                },
                {
                    "role":"user",
                    "content": input
                }
            ]
        )

        retorno: str = saida['message']['content']
        print(f"Respota LLM: {retorno}")

    except Exception as e:
        print("Erro:", e)

chat_ollama()