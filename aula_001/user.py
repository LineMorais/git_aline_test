class User():
    def __init__(self, nome:str, cpf:str, email:str,telefone:str, data_nascimento:str, 
                 nome_mae:str, rua:str, numero:int, complemento:str, bairro:str, 
                 cidade:str, estado:str, cep:str):
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.telefone = telefone
        self.data_nascimento = data_nascimento
        self.nome_mae = nome_mae
        self.rua = rua
        self.numero = numero
        self.complemento = complemento
        self.bairro = bairro
        self.cidade = cidade
        self.estado = estado
        self.cep = cep

    def valida(self):
        print("asdsd")