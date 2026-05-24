import requests

url = "https://pizza-and-desserts.p.rapidapi.com/pizzas"

headers = {
	"x-rapidapi-key": "f0d7ff4bf4msh7a57720c7ed385cp1ca653jsne9890c05e4e9",
	"x-rapidapi-host": "pizza-and-desserts.p.rapidapi.com"
}

response = requests.get(url, headers=headers)

dados = response.json()
dados

for i in dados:
    remover_tamanhos = i.pop('sizeandcrust')
    precos = remover_tamanhos[0]
    novo_preco = {k: v[0]['price'] for k, v in precos.items()}
    for k, v in precos.items():
        print(k)
        print(v[0]['price'])