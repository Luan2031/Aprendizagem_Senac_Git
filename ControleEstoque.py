class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome

        if preco >= 0:
            self.__preco = preco
        else:
            self.__preco = 0
            print("Preço inválido")

        if quantidade >= 0:
            self.__quantidade = quantidade
        else:
            self.__quantidade = 0
            print("Quantidade inválida")


    def cadastrar(self, unidades):
        if unidades > 0:
            self.__quantidade = self.__quantidade + unidades
            print("Estoque adicionado")
        else:
            print("Quantidade inválida")

    def deletar(self, unidades):
        if unidades <= 0:
            print("Quantidade inválida")
        elif unidades > self.__quantidade:
            print("Estoque insuficiente")
        else:
            self.__quantidade = self.__quantidade - unidades
            print("Estoque removido")

    def dados(self):
        print(f"Nome: {self.nome}")
        print(f"Preço: R$ {self.__preco}")
        print(f"Quantidade: {self.__quantidade}")


produto = Produto("Mouse", 200, 500)

print("Notificação de estoque")
produto.cadastrar(100)
print()
print("Notificação de estoque")
produto.deletar(300)
print()

produto.dados()