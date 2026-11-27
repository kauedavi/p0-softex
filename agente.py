import os 
from typing import Dict, List, Any
from dotenv import load_dotenv
from ollama import Client

load_dotenv()

LLM_ENDERECO: str = os.getenv("OLLAMA_LINK", "https://llm-internal.softex:9001")
MODELO: str = os.getenv("MODELO", "qwen3.5:9b-q4_K_M")

client: Client = Client(host=LLM_ENDERECO, verify=False, timeout=120.0)

print(f"rodando no endereco: {LLM_ENDERECO} \nModelo: {MODELO}")

def perguntas_user():
    entrada: str = input("Digite sua mensagem: ")
    return entrada


def chat_ollama():
    input = "diga apenas: OK"
    print("Enviando dados para LLM...")
    
    try:
        saida: Dict[str, Any] = client.chat(
            model=MODELO,
            messages=[
                {
                    "role":"system",
                    "content":"Você é um cara legal"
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