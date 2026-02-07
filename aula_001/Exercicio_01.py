#%%
# Construa uma API GET /verifica_ano que irá receber o ano e retornar se o ano é bissexto ou não.

from fastapi import FastAPI

app = FastAPI()

@app.get("/verifica_ano/{ano}")
def verifica_ano(ano: int):
    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        return {"mensagem": f"O ano {ano} é bissexto."}
    else:
        return {"mensagem": f"O ano {ano} não é bissexto."}