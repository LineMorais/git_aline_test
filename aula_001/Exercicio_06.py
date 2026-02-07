from fastapi import FastAPI,status,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from aula_001.user import User

app = FastAPI()

origins = [
  "http://localhost:9090",
]

app.add_middleware(
  CORSMiddleware,
  allow_origins=origins,
  allow_credentials=True,
  allow_methods=["*"],
  allow_headers=["*"],
)

usuarios = []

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


@app.get("/user/pesquisar")
def get_pesquisar(cpf:str):
    for user in usuarios:
        if cpf == user.cpf:
            return {
                "nome": user.nome,
                "email": user.email,
                "telefone": user.telefone,
                "data_nascimento": user.data_nascimento
            }

@app.get("/user/{cpf}/endereco")
def get_endereco(cpf:str):
    for user in usuarios:
        if cpf == user.cpf:
            return {
                "rua": user.rua,
                "numero": user.numero,
                "complemento": user.complemento,
                "bairro": user.bairro,
                "cidade": user.cidade,
                "estado": user.estado,
                "cep": user.cep
            }
