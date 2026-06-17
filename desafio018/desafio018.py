#Crie a classe churasco, onde seja possivel informar quantas pessoas vão participar
#e mostre quanto de carne deve ser comprado, o cuto total do churasco e o preço total
#por pessoa

from rich import print
from rich.panel import Panel

class Churasco:
    def __init__(self, qPessoa):
        self.qPessoa = qPessoa

    def analizar(self):
        caixa = Panel(f"Analizando [green]Churrasco[/] com: [blue]{self.qPessoa} convidados[/] "
                      f"\ncada participante comerá 0,4Kg e cada Kg custa R$82.40"
                      f"\nRecomendo [blue]comprar 6.000Kg[/] de carne"
                      f"\nO custo total será de [green]R${self.qPessoa*32.96:.2f}[/]"
                      f"\nCada pessoa pagará [yellow]R$32,96[/] para participar", title="Resoltado da analize")
        return print(caixa)

c1 = Churasco(15)
c1.analizar()