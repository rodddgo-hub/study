import json


#-------LIST FUNTIONS-----------
            #CRUD
#---CREATE---
#append()
#extend()
#insert()
#------------
#1.0 APPEND
def append_to_list():
    lista_inicial = []

    def add_item_to_list():
        print("insira o que desejar na lista: ")
        item = input(" >  ")

        lista_inicial.append({item:2}) #adicionando resposta em formato dict na lista

    add_item_to_list()
    print(lista_inicial)

#1.1 EXTEND  
# junta duas listas, sendo a segunda lista inserida após o último elemento da primeira lista

def extend_an_list():
    lista_inicial = [{1:"primeira tarefa", 2:"segunda tarefa", 3:"terceira tarefa"}]
    segunda_lista = [{4:"quarta tarefa", 5:"quinta tarefa", 6:"sexta tarefa"}]

        #NAO IRÁ JUNTAR OS DICTs, SERÃO DOIS ITENS SEPARADOS

    print(lista_inicial)
    print(segunda_lista)

    lista_inicial.extend(segunda_lista)

    print(lista_inicial)

#1.2 INSERT

def insert_in_list():
    lista_inicial = [{"item":1},{"item":2}]

    def insert_item_to_list():
        print("insira o que desejar na lista: ")
        item = input(" >  ")

        lista_inicial.insert(2, {item:3}) #adicionando resposta em formato dict na lista

    insert_item_to_list()
    print(lista_inicial)


#---READ---
#count()
#copy()
#index()
#------------
#2.0 COUNT
def counting_sheeps():
    fruits = ['apple', 'banana', 'cherry', 'cherry','cherry','cherry','cherry','cherry','cherry']
    x = fruits.count("cherry")

    print(x)


#2.1 COPY
def copythelist():
    fruits = ['apple', 'banana', 'cherry']

    second_fruits_list = fruits.copy()

    print(fruits)
    print(second_fruits_list)

#---UPDATE---
#sort()
#reverse()
#------------

#---DELETE---
#clear()
#pop()
#remove()
#------------



#-------DICT FUNTIONS-----------
"""
---KEYS---
   -keys()	Returns a list containing the dictionary's keys
       -get()	Returns the value of the specified key
       -pop()	Removes the element with the specified key
       -setdefault()	Returns the value of the specified key. If the key does not exist: insert the key, with the specified value


---VALUES---
   -values()	Returns a list of all the values in the dictionary
       -popitem()	Removes the last inserted key-value pair
       -fromkeys()	Returns a dictionary with the specified keys and value
       -items()	Returns a list containing a tuple for each key value pair
       -update()	Updates the dictionary with the specified key-value pairs

clear()	Removes all the elements from the dictionary
copy()	Returns a copy of the dictionary
"""
dict_inicial = {}

#1.0 UPDATE
def updating_dict(chave, valor):
    dict_inicial.update({chave:valor})
    print(dict_inicial)

updating_dict(0, "teste01")

#-------JSON FUNTIONS-----------

#-------SETS FUNTIONS-----------

"""
def carregar():
    with open("users.json", "r", encoding="utf-8") as file:
        json_file = json.load(file)
    
    return json_file


def adicionar(valor):
    
    with open("users.json", "w", encoding="utf-8") as file:
        json.dump(valor,file)

arquivo = carregar()
#print(type(arquivo))
arquivo["users"].append({"user3":3})
adicionar(arquivo)"""