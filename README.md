# Projeto Async Views com Django

Projeto desenvolvido para demonstrar o funcionamento de **views assíncronas** no Django utilizando **ASGI**, **Uvicorn** e **HTTPX**.

## Funcionalidades

* **View Assíncrona (`/contador/`)**: Executa uma contagem paralela de 1 a 6 segundos no terminal (via `asyncio.sleep` e `asyncio.gather`) enquanto realiza uma requisição HTTP assíncrona local.
* **API Fictícia (`/api-ficticia/`)**: Endpoint local que retorna dados em formato JSON para simular o consumo externo sem bloquear o *event loop*.

## Tecnologias Utilizadas

* Python 3
* Django
* Uvicorn (Servidor ASGI)
* HTTPX (Cliente HTTP assíncrono)

## Como Executar o Projeto

1. **Clone o repositório e acesse a pasta do projeto:**
   ```bash
   git clone <url-do-seu-repositorio>
   cd async-views
   ```

2. **Crie e ative o ambiente virtual:**
   * **Windows (PowerShell):**
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   * **Linux/macOS:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Instale as dependências:**
   ```bash
   pip install django uvicorn httpx
   ```
   *(Ou `pip install -r requirements.txt`, caso o arquivo esteja presente no projeto).*

4. **Inicie o servidor ASGI com Uvicorn:**
   ```bash
   uvicorn asyncviews.asgi:application --reload
   ```

5. **Teste no navegador:**
   Acesse `http://127.0.0` e acompanhe a contagem de 1 a 6 sendo exibida em tempo real no terminal.
