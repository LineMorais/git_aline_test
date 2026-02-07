# 2) Propriedades e tipos diferentes de atributos

# Crie uma classe Book com:

# Título
# Autor
# Lista de capítulos, cada capítulo deve ter título e número da página

# Crie um método para adicionar capítulos à lista.
# Crie um método summary() que irá imprimir todos os capítulos simulando a página de Sumário de um livro.

class Book:
    def __init__(self, titulo:str, autor:str, titulo_capitulo:str, numero_pagina:int, capitulo:list):
        self.titulo = titulo
        self.autor = autor
        self.titulo_capitulo = titulo_capitulo
        self.numero_pagina = numero_pagina
        self.capitulo = []


    def adicionar_capitulo(self, titulo_capitulo, numero_pagina):
        self.capitulo.append(titulo_capitulo, numero_pagina)
        return {'mensagem':f'Capitulo adicionado!'}

    # def summary():



book = Book('Python para excel', 'Zumstein', 'Por que Python para excel?', 3)

book.adicionar_capitulo(
    titulo_capitulo ='Ambiente de Desenvolvimento',
    numero_pagina = 21
)
# capitulo2 = book.adicionar_capitulo(
#     titulo_capitulo ='Primeiros Passos com Python', 
#     numero_pagina = 45
# )