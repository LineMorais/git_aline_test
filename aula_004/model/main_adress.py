from pydantic import BaseModel, Field
from pydantic_br_validator import CEP


class Adress(BaseModel):
    street: str = Field(min_length=3, max_length=100, description="Nome da rua com mínimo 3 a 100")
    number: int = Field(description="Aceita apenas número")
    complement: str = Field(min_length=2, max_length=50, description="Complemento com mínimo 2 a 50")
    neighborhood: str = Field(min_length=2, max_length=50, description="Bairro com mínimo 2 a 50")
    city: str = Field(min_length=2, max_length=50, description="Bairro com mínimo 2 a 50")
    state: str = Field(min_length=2, max_length=2, description="Estado com no mínimo 2")
    zip_code: CEP = Field(description=" CEP (com ou sem máscara)")
