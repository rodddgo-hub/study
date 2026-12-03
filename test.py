from routes.client import _carregar_pessoas as carregarP

a= carregarP().get('pessoas')

print(a)