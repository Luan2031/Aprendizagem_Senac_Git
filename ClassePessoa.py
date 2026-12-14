class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        
        if idade >= 0:
            self.__idade = idade
        else:
            self.__idade = 0

    def consultar_idade(self):
        return self.__idade

    def alterar_idade(self, idade):
        if idade >= 0:
            self.__idade = idade
        else:
            print("Idade inválida")

pessoa = Pessoa("Alex", -1)

print(pessoa.consultar_idade())

pessoa.alterar_idade(-1)

print(pessoa.consultar_idade())