#crie a classe gamer, onde podemos cadatrar nome, nick e jogos favoritos de uma pessoa
#crie tambem um metodo que permita mostrar a ficha desse gamer.

from rich import print
from  rich.panel import Panel

class Gamer:
     def __init__(self, nome, nick, jogos_favoritos=None):
          self.name = nome
          self.nick = nick
          self.jogos_favoritos = []

     def add_favoritos(self, nJogo):
          self.jogos_favoritos.append(nJogo)
          self.jogos_favoritos.sort()

     def mostrarseparado(self, lista):
          for games in lista:
               print(games)

     def ficha(self):
          caixa = Panel(f"Nome Real: {self.name}"
                        f"\nJogos favoritos: {self.jogos_favoritos}", title=f"Jogador: {self.nick}")
          return print(caixa)

jogador1 = Gamer("Marcondes", "Serjão Beranteiro")
jogador1.add_favoritos("The legend of zelda")
jogador1.add_favoritos("Super mario bros")
jogador1.ficha()
