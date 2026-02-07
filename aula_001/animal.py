# Herança — classes pai e filho

# Crie uma classe Animal com:

# atributos name e sound
# método make_sound()

# Crie duas classes que herdam Animal:

# Dog (som: "Aoao")
# Cat (som: "meow")

# Instancie os dois animais e chame make_sound(), deve imprimir a mensagem “O animal XXX faz o som YYY“

class Animal:
    def __init__(self, nome:str, sound:str):
        self.nome = nome
        self.sound = sound
    
    def make_sound(self):
        return {"mensagem": f'O animal {self.nome} faz o som {self.sound}'}