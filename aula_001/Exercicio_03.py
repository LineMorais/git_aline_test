# 1) Criar uma classe simples

# Crie uma classe Car. A classe deve ter:

# Um atributo brand que deve ser recebido no construtor default
# Um método show_brand() que imprime “A marca do carro é XXX”.

class Car:
    def __init__(self, brand:str):
        self.brand = brand

    def show_brand(self):
        print(f'A marca do carro é {self.brand}')

    
carro = Car("FIAT")

carro.show_brand()

