#crie a classe controle remoto, onde vamos simular o funcionamento de um controle
#simples (canal volume liga e desliga)
from rich.panel import Panel
from rich import print

class Controle:
    def __init__(self, onoff=False):
        self.onoff = onoff

    def ligada(self, ap):
        if self.onoff == False:
            self.onoff = True
        else:
            self.onoff = False

