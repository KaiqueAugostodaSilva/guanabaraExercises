#crie uma classe livro, que vai simula a passagem de paginas de um livro,
#consideranto tambem se o usuario chegol ao fim da leitura.
from rich import print

class Livro:
    def __init__(self, titulo, paginas):
        self.nome = titulo
        self.paginas = paginas
        self.pa = 1

    def avancar_paginas(self, paginas):
        if self.paginas < self.pa + paginas:
            print("O Usuario terminou o livro.")
        else:
            print("Paginas avançadas com sucesso.")
            self.pa += paginas

#Execusão do codigo
l1 = Livro("Coisas que você não sabia", 20)