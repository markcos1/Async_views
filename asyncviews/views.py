import asyncio
import httpx
from django.http import JsonResponse


def api_ficticia_view(request):
    return JsonResponse({
        'usuario': 'aluno_django',
        'status_da_aula': 'aprendendo_async',
        'plataforma': 'Uvicorn + HTTPX'
    })


# Função assíncrona responsável pela contagem no terminal
async def contar_segundos():
    for num in range(1, 7):
        await asyncio.sleep(1)
        print(f"Contagem assíncrona no terminal: {num}")


async def contador_tempo_view(request):
    loop = asyncio.get_event_loop()
    inicio = loop.time()

    url_local = 'http://localhost:8000/api-ficticia/'

    # Função interna para buscar os dados da API
    async def buscar_dados_api():
        async with httpx.AsyncClient() as client:
            try:
                resposta = await client.get(url_local)
                if resposta.status_code == 200:
                    return resposta.json()
                return {'erro': f'Status inesperado: {resposta.status_code}'}
            except Exception as e:
                return {'erro': f'Falha ao conectar na API local: {str(e)}'}

    # Executa a contagem no terminal E a requisição HTTP em paralelo
    _, dados_da_api = await asyncio.gather(
        contar_segundos(),
        buscar_dados_api()
    )

    fim = loop.time()
    tempo_total = round(fim - inicio, 2)

    return JsonResponse({
        'status': 'Sucesso',
        'mensagem': 'Dados obtidos de forma assíncrona localmente!',
        'tempo_total': f'{tempo_total} segundos',
        'dados_recebidos': dados_da_api
    },
    json_dumps_params={'ensure_ascii': False}
    )




