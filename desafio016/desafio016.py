#crie a classe funcionario, onde podemos cadastrar NOME, SETOR e CARGO.
#crietambem um metodo que permita o funcionario se apresentar.

class Funcionario:
    """
        Cria uma classe funcionario que armazena dados como NOME, CARGO E SETOR.
    """

    #Atributos da classe Funcionario.
    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    #Metodo Apresentação().
    def apresentação(self):
        return f"Ola sou {self.nome} e sou {self.cargo} do setor de {self.setor} da empresa curso em video"


#execusãoo do codigo
c1 = Funcionario("Maria", "Administração", "Diretora")
print(c1.apresentação())

c2 = Funcionario("Juão", "Contabilidade", "Lider")
print(c2.apresentação())