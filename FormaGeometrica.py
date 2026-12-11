class FormaGeometrica:
    def calcular_area(self):
        pass

class Quadrado(FormaGeometrica):
    def __init__(self, lado):
        self.lado = lado
        super().__init__()

    def calcular_area(self):
        return self.lado * self.lado

quadrado = Quadrado(5)

print(f"Área do quadrado: {quadrado.calcular_area()}")

class Retangulo(FormaGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
        super().__init__()

    def calcular_area(self):
        return self.base * self.altura

retangulo = Retangulo(5, 5)

print(f"Área do Retangulo: {retangulo.calcular_area()}")

class Circulo(FormaGeometrica):
    def __init__(self, pi, raio):
        self.pi = pi
        self.raio = raio 
        super().__init__()

    def calcular_area(self):
        return self.pi * (self.raio * self.raio)

circulo = Circulo(3.14, 2)

print(f"Área do Circulo: {circulo.calcular_area()}")



areas = [quadrado, retangulo, circulo]

for areas in areas:
    print(areas.calcular_area())