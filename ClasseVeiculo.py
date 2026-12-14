from abc import ABC, abstractmethod

class Veiculo(ABC):
    def __init__(self, nome, ano, marca, cor, placa):
        self.nome = nome
        self.ano = ano
        self.marca = marca
        self.cor = cor
        self.placa = placa

    def ligar(self):
        print("Veículo ligado")

    def desligar(self):
        print("Veículo desligado")

    @abstractmethod
    def mover(self):
        pass

class Carro(Veiculo):
    def mover(self):
        print("Dirigindo o Carro")

class Moto(Veiculo):
    def mover(self):
        print("Pilotando a moto.")  

carro = Carro("Civic", 2024, "Honda", "Preto", "ABC1234")
moto = Moto("CG", 2023, "Honda", "Vermelha", "XYZ5678")

print("===Carro===")
carro.ligar()
carro.mover()
carro.desligar()
print()
print("===Moto===")
moto.ligar()
moto.mover()
moto.desligar()  