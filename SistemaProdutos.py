class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class ProdutoFisico(Produto):
    def __init__(self, nome, preco, peso):
        super().__init__(nome, preco)
        self.peso = peso

    def calcular_preco_final(self):
        self.frete = self.preco * 0.10
        self.preco_final = self.preco + self.frete
        return self.preco_final

class ProdutoDigital(Produto):
    def __init__(self, nome, preco, tamanho_arquivo):
        super().__init__(nome, preco)
        self.tamanho_arquivo = tamanho_arquivo

    def calcular_preco_final(self):
        self.taxa = self.preco * 0.05
        self.preco_final = self.preco + self.taxa
        return self.preco_final


produtos = [
    ProdutoFisico("Notebook", 2000, 2.5),
    ProdutoFisico("Smartphone", 1500, 0.2),
    ProdutoFisico("Cadeira Gamer", 1200, 18.0),
    ProdutoFisico("Fone de Ouvido", 250, 0.3),
    ProdutoFisico("Teclado Mecânico", 320, 0.9),
    ProdutoDigital("Curso Java", 100, 500),
    ProdutoDigital("E-book Python", 45, 25),
    ProdutoDigital("Licença Antivírus", 120, 150),
    ProdutoDigital("Pack de Ícones", 35, 120),
    ProdutoDigital("Template de Planilhas", 60, 15),
]

for produto in produtos:
    print(f"{produto.nome}: R$ {produto.calcular_preco_final()}")
