import requests

url = 'http://172.25.253.124:5000/put_alunos'

id = 3
dados = {"id": id, "nome": "PezinReiDelas", "email": "pezinAmaOVasco@gmail.com"}

response = requests.put(f"{url}/{id}", json=dados)

print(response.status_code)
print(response.json())



import requests

url = 'http://172.25.253.124:5000/deletar_alunos'

id = 3

response = requests.delete(f"{url}/{id}")
print(response.status_code)
