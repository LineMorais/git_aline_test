from fastapi import FastAPI,Request,status,HTTPException
from aula_004.model.main_user import User

app = FastAPI()
# user  = User()
usuarios = []

@app.get("/users/{userid}")
def get_users(userid:str):
    return{"menagem": f"O ID do usuário é {userid}!"}

@app.get("/product")
def get_product(productid:str = None, productName:str = None):
    return {
        "productid": productid,
        "productName": productName
        }

@app.get("/info")
def get_info(request:Request):
    return{
        "headers_values": dict(request.headers),
        "ip": request.client.host,
        "user_agent": request.headers.get("User-Agent")
    }

# @app.get("/user/{cpf}/endereco")
# def get_endereco(cpf:str):
#     return{
#     "rua": user.rua,
#     "numero": user.numero,
#     "complemento": user.complemento,
#     "bairro": user.bairro,
#     "cidade": user.cidade,
#     "estado": user.estado,
#     "cep": user.cep
#     }

@app.post("/user/adicionar", status_code=status.HTTP_201_CREATED)
def post_adicionar(payload:dict):
    chaves_payload = [
       "nome","cpf","email","telefone","data_nascimento","nome_mae","endereco"
    ]

    chaves_endereco = [
        "rua","numero","complemento","bairro","cidade","estado","cep"
    ]

    for chave in chaves_payload:
        if chave not in payload:
            raise HTTPException(
                status_code=400,
                detail=f"Informe o campo '{chave}'"
        )

    for chave in chaves_endereco:
        if chave not in payload["endereco"]:
            raise HTTPException(
                status_code=400,
                detail=f"Informe o campo '{chave}'"
        )

    for user in usuarios:
        if payload["cpf"] == user.cpf:
            raise HTTPException(
                status_code=409,
                detail=f"Usuário já cadastrado '{user.cpf}'"
        )

    user = User(
        nome=payload["nome"],
        cpf=payload["cpf"],
        email=payload["email"],
        telefone=payload["telefone"],
        data_nascimento=payload["data_nascimento"],
        nome_mae=payload["nome_mae"],
        rua=payload["endereco"]["rua"],
        numero=payload["endereco"]["numero"],
        complemento=payload["endereco"]["complemento"],
        bairro=payload["endereco"]["bairro"],
        cidade=payload["endereco"]["cidade"],
        estado=payload["endereco"]["estado"],
        cep=payload["endereco"]["cep"]
    )
    usuarios.append(user)
    return {
        "mensagem":"Usuario cadastrado"
    }

# @app.get("/mostra_o_banco")
# def mostra_o_banco():
#     for usuario in adicionar_usuario:
#         print(f"====== Usuario {usuario.nome}", end="\n\n")
