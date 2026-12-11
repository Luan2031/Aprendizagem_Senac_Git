
class Veiculo:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    def exibir_informacoes(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Ano: {self.ano}")


class Carro(Veiculo):
    def __init__(self, marca, modelo, ano, quantidade_portas):
        super().__init__(marca, modelo, ano)
        self.quantidade_portas = quantidade_portas


class Moto(Veiculo):
    def __init__(self, marca, modelo, ano, cilindradas):
        super().__init__(marca, modelo, ano)
        self.cilindradas = cilindradas


class Caminhao(Veiculo):
    def __init__(self, marca, modelo, ano, capacidade_carga):
        super().__init__(marca, modelo, ano)
        self.capacidade_carga = capacidade_carga


dados_carro = Carro("Fiat", "Uno", 2015, 4)
dados_moto = Moto("Honda", "CB 300", 2022, 300)
dados_caminhao = Caminhao("Volvo", "FH", 2023, 20)

print("CARRO")
dados_carro.exibir_informacoes()
print()
print("Moto")
dados_moto.exibir_informacoes()
print()
print("Caminhão")
dados_caminhao.exibir_informacoes()