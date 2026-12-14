from abc import ABC, abstractmethod

class Livro:
    def __init__(self, titulo, autor, quantidade_disponivel):
        self.titulo = titulo
        self.autor = autor
        self.__quantidade_disponivel = quantidade_disponivel

    def emprestar(self, quantidade):
        if quantidade <= 0:
            return "Quantidade inválida."

        if quantidade > self.__quantidade_disponivel:
            return "Livros indisponíveis para empréstimo."

        self.__quantidade_disponivel = self.__quantidade_disponivel - quantidade
        return "Empréstimo realizado com sucesso."

    def devolver(self, quantidade):
        if quantidade <= 0:
            return "Quantidade inválida."

        self.__quantidade_disponivel =self.__quantidade_disponivel + quantidade
        return "Devolução realizada com sucesso."

    def consultar_disponibilidade(self):
        return self.__quantidade_disponivel


class UsuarioBiblioteca(ABC):
    @abstractmethod
    def consultar_limite_emprestimos(self):
        pass


class Aluno(UsuarioBiblioteca):
    def consultar_limite_emprestimos(self):
        return 3


class Professor(UsuarioBiblioteca):
    def consultar_limite_emprestimos(self):
        return 5

livro = Livro("Dom Casmurro", "Machado de Assis", 5)

aluno = Aluno()
professor = Professor()

print(f"{livro.emprestar(5)}")
print(livro.consultar_disponibilidade())

print(livro.devolver(0))
print(livro.consultar_disponibilidade())

print(aluno.consultar_limite_emprestimos())
print(professor.consultar_limite_emprestimos())