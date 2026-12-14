class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

class Aluno(Pessoa):
    def __init__(self, nome, idade, matricula, nota):
        super().__init__(nome, idade)
        self.matricula = matricula
        self.nota = nota

    def apresentar(self):
        print(f"Nome: {self.nome}")
        print(f"Idade:{self.idade}")
        print(f"Matricula: {self.matricula}")
        print(f"Nota: {self.nota}")

class Professor(Pessoa):
    def __init__(self, nome, idade, disciplina, salario):
        super().__init__(nome, idade)
        self.disciplina = disciplina
        self.salario = salario

    def apresentar(self):
        print(f"Nome: {self.nome}")
        print(f"Idade:{self.idade}")
        print(f"Disciplina: {self.disciplina}")
        print(f"Salário: {self.salario}")
      
class Coordenador(Pessoa):
    def __init__(self, nome, idade, setor, salario):
        super().__init__(nome, idade)
        self.setor = setor
        self.salario = salario
        
    def apresentar(self):
        print(f"Nome: {self.nome}")
        print(f"Idade:{self.idade}")
        print(f"Setor: {self.setor}")
        print(f"Salário: {self.salario}")

apresentar_aluno = Aluno("Carlos",16,432912,8)
apresentar_Professor = Professor("Gustavo",28,"Biologia",5500)  
apresentar_coordenador = Coordenador("Carlos",35,"RH",6890)

print("===Aluno===")
apresentar_aluno.apresentar()
print()
print("===Professor===")
apresentar_Professor.apresentar()
print()
print("===Coordenador===")
apresentar_coordenador.apresentar()

apresentacoes = [
    Aluno("Carlos", 16, 432912, 8),
    Professor("Gustavo", 28, "Biologia", 5500),
    Coordenador("Carlos", 35, "RH", 6890)
]

for pessoa in apresentacoes:
    pessoa.apresentar()
    print()