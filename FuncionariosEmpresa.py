class funcionarios:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

class gerente(funcionarios):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self.bonus = bonus

    def dados_gerente(self):
        print(f"Nome: {self.nome}")
        print(f"Salário: {self.salario}")
        print(f"Bonus: {self.bonus}")

class desenvolvedor(funcionarios):
    def __init__(self, nome, salario, linguagem_programacao):
        super().__init__(nome, salario)
        self.linguagem_programacao = linguagem_programacao

    def dados_desenvolvedor(self):
        print(f"Nome: {self.nome}")
        print(f"CPF: {self.salario}")
        print(f"Matrícula: {self.linguagem_programacao}")


dados_desenvolvedor = desenvolvedor("Carlos", 2500, "Java")
dados_gerente = gerente("Pedro", 6700, 2500)

print("Gerente")
dados_gerente.dados_gerente()
print()
print("Desenvolvedor")
dados_desenvolvedor.dados_desenvolvedor()