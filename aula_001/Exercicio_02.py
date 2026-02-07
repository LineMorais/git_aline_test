#%% 
# Construa uma API GET /cadastrar_cliente que irá receber nome, idade, sexo e 
# retornar 201 dizendo "O cliente {nome} de {idade} anos do sexo {sexo} foi cadastrado com sucesso!".

from fastapi import FastAPI

app = FastAPI()

@app.get("/cadastrar_cliente/{nome}/{idade}/{sexo}")
def cadastrar_ciente(nome: str, idade: int, sexo:str):
    return {'mensagem':f'O cliente {nome} de {idade} anos do sexo {sexo} foi cadastrado com sucesso!'}