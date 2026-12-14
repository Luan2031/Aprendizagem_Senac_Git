class Instrumento:
    def tocar(self):
        pass


class Violao(Instrumento):
    def tocar(self):
        print("Violão tocando...")


class Piano(Instrumento):
    def tocar(self):
        print("Piano tocando...")


class Bateria(Instrumento):
    def tocar(self):
        print("Bateria tocando...")


instrumentos = [Violao(), Piano(), Bateria()]

for instrumento in instrumentos:
    instrumento.tocar()