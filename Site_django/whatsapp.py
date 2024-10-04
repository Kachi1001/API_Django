import requests
from decouple import config

url = 'http://servidor.exemplo:3000/client/sendMessage/gestao-dados'
def enviarMSG(numero,mensagem):
    obj = {"chatId": f"55{numero}@c.us","contentType": "string","content": str(mensagem)}
    headers = {'accept': '*/*', 'Content-Type': 'application/json', 'x-api-key':config('WP_API', 'tecnika.com.br')}
    requests.post(url, json=obj, headers=headers)
    return