# P0-softex | TrendsIA

![Softex](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR2RpsmmqQmRD5zB7Jw_S4DrpBn-jaUMKgwqnlShtpDjw&s)

Agente conversacional em Python integrado ao servidor interno de modelos da plataforma Softex (`llm-internal.softex`), containerizado com Docker para execução isolada e portabilidade entre ambiente local e nuvem.

---

## Arquitetura e Tecnologias

* **Linguagem:** Python 3.11+
* **Cliente LLM:** `ollama` (com suporte a SSL interno via `verify=False`)
* **Gerenciamento de Configuração:** `python-dotenv`
* **Containerização:** Docker (`python:3.11-slim`)

---

## Estrutura do Projeto

```text
.
├── agente.py           # Lógica principal de conexão e envio de prompts para a LLM
├── requirements.txt    # Dependências do projeto Python
├── Dockerfile          # Receita de build da imagem Docker
├── .env                # Variáveis de ambiente locais (não versionar)
└── README.md           # Documentação do projeto

```

---

## Configuração de Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto (para execução local) ou configure diretamente no painel de variáveis do **Devel LLM Portal** (para deploy):

```env
OLLAMA_LINK=[https://llm-internal.softex:9001](https://llm-internal.softex:9001)
MODELO=qwen3.5:9b-q4_K_M

```

---

## Como Executar

### 1. Ambiente Local (Desenvolvimento)

Instale as dependências e execute o script diretamente no terminal:

```bash
pip install -r requirements.txt
python agente.py

```

*(Nota: o endpoint `https://llm-internal.softex:9001` só é acessível de dentro da rede interna da Softex. Para testes locais fora da rede, aponte `OLLAMA_LINK` para uma instância local do Ollama, como `http://localhost:11434`.)*

### 2. Empacotamento e Deploy via Docker (Plataforma Softex)

Com o **Docker Desktop** em execução, gere a imagem e exporte o arquivo `.tar` utilizando seu identificador:

```bash
# 1. Construir a imagem Docker
docker build -t kauedavirochagmailcom:latest .

# 2. Exportar a imagem para upload no portal
docker save --output kauedavirochagmailcom.tar kauedavirochagmailcom:latest

```

**No Devel LLM Portal:**

1. Clique em **Enviar container** e faça o upload do arquivo `.tar`.
2. Cadastre as variáveis de ambiente `OLLAMA_LINK` e `MODELO`.
3. Clique em **Iniciar** e acompanhe a saída em **Logs**.

---

## Status do Projeto

* [x] Conexão validada com o servidor interno (`https://llm-internal.softex:9001`)
* [x] Empacotamento Docker e pipeline de deploy `.tar` funcionais
* [x] Validação de inferência via Logs no Devel LLM Portal
* [ ] Adicionar histórico de conversa (memória de contexto)
* [ ] Expor interface web / API na porta `80` para interação direta pelo navegador

```

```