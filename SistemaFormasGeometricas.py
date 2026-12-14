from abc import ABC, abstractmethod

class FormaGeometrica(ABC):
    def __init__(self):
        super().__init__()

    @abstractmethod
    def calcular_area(self):
        pass


class Quadrado(FormaGeometrica):
    def __init__(self, lado):
        super().__init__()
        self.lado = lado

    def calcular_area(self):
        return self.lado * self.lado


class Retangulo(FormaGeometrica):
    def __init__(self, base, altura):
        super().__init__()
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura


class Circulo(FormaGeometrica):
    def __init__(self, raio):
        super().__init__()
        self.raio = raio

    def calcular_area(self):
        pi = 3.14
        return pi * (self.raio * self.raio)


quadrado = Quadrado(5)
retangulo = Retangulo(4, 6)
circulo = Circulo(3)

print(quadrado.calcular_area())
print(retangulo.calcular_area())
print(circulo.calcular_area())