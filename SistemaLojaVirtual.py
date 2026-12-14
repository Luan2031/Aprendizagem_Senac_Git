from abc import ABC, abstractmethod

class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.__preco = preco
        self.__estoque = estoque

    @property
    def preco(self):
        return self.__preco

    @property
    def estoque(self):
        return self.__estoque

    def adicionar_estoque(self, quantidade):
        if quantidade > 0:
            self.__estoque += quantidade
            print("Estoque atualizado!")

    def remover_estoque(self, quantidade):
        if quantidade > 0 and quantidade <= self.__estoque:
            self.__estoque -= quantidade
            print("Produto vendido!")
        else:
            print("Estoque insuficiente!")


class MetodoPagamento(ABC):

    @abstractmethod
    def pagar(self, valor):
        pass


class CartaoCredito(MetodoPagamento):
    def pagar(self, valor):
        return f"Pagamento de R$ {valor} realizado no cartão."


class Pix(MetodoPagamento):
    def pagar(self, valor):
        return f"Pagamento de R$ {valor} realizado via Pix."


class Boleto(MetodoPagamento):
    def pagar(self, valor):
        return f"Boleto de R$ {valor} gerado com sucesso."


class Compra:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    def finalizar_compra(self, metodo_pagamento):
        if self.quantidade <= 0:
            print("Quantidade inválida!")
            return

        if self.quantidade > self.produto.estoque:
            print("Estoque insuficiente!")
            return

        total = self.produto.preco * self.quantidade

        self.produto.remover_estoque(self.quantidade)

        print(metodo_pagamento.pagar(total))


produto = Produto("Notebook", 2500.00, 10)

compra = Compra(produto, 2)

pagamento = Pix()

compra.finalizar_compra(pagamento)

print("Estoque restante:", produto.estoque)