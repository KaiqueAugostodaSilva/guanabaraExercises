#crie a classe produto, onde podemos cadatrar NOME e o PREÇO.
#crie tambem um metodo que mostre uma etiqueta com o preço do produto.

from rich import print
from rich.panel import Panel

class Produto:

    def __init__(self, nome, preco):
        self.nome = nome
        self.preco  = preco

    def etiqueta(self):
        caixa = Panel(f"{self.nome} \nR${self.preco:.2f}", title="PRODUTO", width=30)
        return print(caixa)

#execução do codigo
p1 = Produto("Banana Gamer", 20000)
p1.etiqueta()
