#crie a classe caneta, que simule o funcionamento de uma caneta colorida,
#podendo escrever frases de cor relativa

from rich import print
from rich.panel import Panel

class Caneta:
    def __init__(self, cor, tamdestam):
        self.cor = cor
        self.tamdetam = tamdestam

    def identificaCor(self, cor, escrita):
        if cor == "vermelho":
            return print(f"[red]{escrita}[/]")

    def destampar(self):
        return None

    def tampar(self):
        return None

