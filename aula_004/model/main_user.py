from datetime import date
from pydantic import BaseModel, Field, EmailStr
from pydantic_br_validator import CPF
from model.main_adress import Adress

# from pydantic_extra_types.phone_numbers import PhoneNumberValidator


class User(BaseModel):
    name: str = Field(min_length=2, max_length=100, description="Nome do usuário com no mínimo 2 a 100")
    cpf: CPF = Field(description="Aceita apenas dígitos (sem formatação)")
    age: int = Field(ge=18, le=80, description="Idade do usuário de 18 a 80 anos")
    email: EmailStr = Field(description="Emaill do usuário")
    # telephone: PhoneNumberValidator = Field(description="Telefone do usuário no formato com DD+Numero")
    birth_date: date = Field(description="Data de Nascimento do usuário")
    mother_name: str = Field(min_length=2, max_length=100, description="Nome da mãe do usuário com no mínimo 2 a 100")
    adress: Adress
