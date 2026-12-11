class Transporte:
    def __init__(self, capacidade, velocidade_maxima):
        self.capacidade = capacidade
        self.velocidade_maxima = velocidade_maxima

class Onibus(Transporte):
    def __init__(self, capacidade, velocidade_maxima):
        super().__init__(capacidade, velocidade_maxima)

    def iniciar_viagem(self):
        print(f"Capacidade: {self.capacidade}")
        print(f"Velocidade Máxima: {self.velocidade_maxima}")
        print("O ônibus está iniciando uma viagem pela estrada.")

class Aviao(Transporte):
    def __init__(self, capacidade, velocidade_maxima):
        super().__init__(capacidade, velocidade_maxima)

    def iniciar_viagem(self):
        print(f"Capacidade: {self.capacidade}")
        print(f"Velocidade Máxima: {self.velocidade_maxima}")
        print("O avião está iniciando uma viagem pelo céu.")

class Navio(Transporte):
    def __init__(self, capacidade, velocidade_maxima):
        super().__init__(capacidade, velocidade_maxima)

    def iniciar_viagem(self):
        print(f"Capacidade: {self.capacidade}")
        print(f"Velocidade Máxima: {self.velocidade_maxima}")
        print("O navio está iniciando uma viagem pelo mar.")

def realizar_viagem(transporte):
    transporte.iniciar_viagem()

onibus = Onibus(90, 90)
aviao = Aviao(400, 900)
navio = Navio(7600, 40)

print("====== Ônibus ========")
realizar_viagem(onibus)
print()
print("====== Avião ========")
realizar_viagem(aviao)
print()
print("====== Navio ========")
realizar_viagem(navio)