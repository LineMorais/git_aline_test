from typing import List
from fastapi import FastAPI,status,HTTPException
from model.main_user import User

app = FastAPI()

usuarios:List[User] = []

@app.put("/user/add", status_code=status.HTTP_201_CREATED)
def add_user(user:User):
    for _user in usuarios:
        if _user.cpf == user.cpf:
            raise HTTPException(
                status_code=409,
                detail=f"Usuário já cadastrado '{user.cpf}'"
        )
    usuarios.append(user)
    return {
        "message": "Usuário cadastrado com sucesso!"
    }

@app.get("/user/pesquisar/{cpf}")
def get_pesquisar(cpf:str):
    for _user in usuarios:
        if _user.cpf == cpf:
            return _user
    return {
        "message": "Usuário não existente!"
    }

@app.get("/user/usuarios")
def get_users():
    return usuarios

# @pp.delete("/user/{cpf}")




# class UpdateUser(BaseModel):
#     age: int = Field(ge=18, le=80, description="Idade do usuário de 18 a 80 anos")
#     email: EmailStr = Field(description="Emaill do usuário")
#     adress: Adress
# @app.post("/user/update", status_code=status.HTTP_200_OK)
# def xpto(receive_user: UpdateUser):
#     for user in usuarios:
#         if user.cpf == receive_user.cpf:
#             user.adress = receive_user.adress
#             user.age = receive_user.age
#             user.email = receive_user.email