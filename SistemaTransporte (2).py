from abc import ABC, abstractmethod

class Transporte(ABC):
    def __init__(self, passageiros):
        self.__passageiros = passageiros

    @property
    def passageiros(self):
        return self.__passageiros

    @abstractmethod
    def calcular_tarifa(self):
        pass

    @abstractmethod
    def iniciar_viagem(self):
        pass


class Onibus(Transporte):
    def __init__(self, passageiros):
        super().__init__(passageiros)

    def calcular_tarifa(self):
        return self.passageiros * 5

    def iniciar_viagem(self):
        return "Ônibus iniciando viagem"


class Metro(Transporte):
    def __init__(self, passageiros):
        super().__init__(passageiros)

    def calcular_tarifa(self):
        return self.passageiros * 4

    def iniciar_viagem(self):
        return "Metrô iniciando viagem"


class Taxi(Transporte):
    def __init__(self, passageiros):
        super().__init__(passageiros)

    def calcular_tarifa(self):
        return 10 + (self.passageiros * 3)

    def iniciar_viagem(self):
        return "Táxi iniciando viagem"


onibus = Onibus(30)
metro = Metro(50)
taxi = Taxi(2)

print(onibus.iniciar_viagem())
print("Tarifa:", onibus.calcular_tarifa())

print(metro.iniciar_viagem())
print("Tarifa:", metro.calcular_tarifa())

print(taxi.iniciar_viagem())
print("Tarifa:", taxi.calcular_tarifa())