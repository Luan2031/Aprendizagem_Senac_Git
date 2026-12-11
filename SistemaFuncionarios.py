class Funcionarios:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

class FuncionarioCLT(Funcionarios):
    def __init__(self, nome, salario, desconto):
        super().__init__(nome, salario)
        self.desconto = desconto

    def calcular_pagamento(self):
        print(f"Nome: {self.nome}") 
        self.desconto = self.salario * 0.10
        self.salario = self.salario - self.desconto
        print(f"Salário: {self.salario}") 

class FuncionarioPJ(Funcionarios):
    def __init__(self, nome, salario,acrecido):
        super().__init__(nome, salario)
        self.acrecido = acrecido

    def calcular_pagamento(self):
        print(f"Nome: {self.nome}") 
        self.acrecido = self.salario * 0.15
        self.salario = self.salario + self.acrecido
        print(f"Salário: {self.salario}") 


pagamentoCLT = FuncionarioCLT("Gustavo",1621,10)
pagamentoPJ = FuncionarioPJ("Pedro",15000,15)

print("FuncionarioCLT")
pagamentoCLT.calcular_pagamento()
print()
print("FuncionarioPJ")
pagamentoPJ.calcular_pagamento()