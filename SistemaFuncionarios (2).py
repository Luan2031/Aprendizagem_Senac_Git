from abc import ABC, abstractmethod

class Funcionario(ABC):
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula

    @abstractmethod
    def calcular_salario(self):
        pass

class FuncionarioCLT(Funcionario):
    def __init__(self, nome, matricula, salario_fixo):
        super().__init__(nome, matricula)
        self.salario_fixo = salario_fixo

    def calcular_salario(self):
        return self.salario_fixo

    def dados_funcionarios(self):
            print(f"Nome: {self.nome}")
            print(f"Matrícula: {self.matricula}")
            print(f"Salário: R$ {self.calcular_salario()}")


class FuncionarioPJ(Funcionario):
    def __init__(self, nome, matricula, valor_hora, horas_trabalhadas):
        super().__init__(nome, matricula)
        self.valor_hora = valor_hora
        self.horas_trabalhadas = horas_trabalhadas

    def calcular_salario(self):
        return self.valor_hora * self.horas_trabalhadas

    def dados_funcionarios(self):
        print(f"Nome: {self.nome}")
        print(f"Matrícula: {self.matricula}")
        print(f"Salário: R$ {self.calcular_salario()}")
        print(f"Horas trabalhadas: {self.horas_trabalhadas}")


funcionarioclt = FuncionarioCLT("Carlos", 101, 3000)
funcionariopj = FuncionarioPJ("Ana", 102, 50, 200)

print("=== DADOS CLT ===")
funcionarioclt.dados_funcionarios()
print()
print("=== DADOS PJ ===")
funcionariopj.dados_funcionarios()