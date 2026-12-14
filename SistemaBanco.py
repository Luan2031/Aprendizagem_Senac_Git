class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo = self.saldo + valor

    def saca(self, valor):
        if valor <= self.saldo:
            self.saldo = self.saldo - valor
        else:
            print("Saldo insuficiente")
            print(f"Saldo R${self.saldo}")


class ContaCorrente(ContaBancaria):
    def __init__(self, titular, saldo):
        super().__init__(titular, saldo)

    def extrato(self):
        print("Conta Corrente")
        print(f"Titular: {self.titular}")
        print(f"Saldo: R${self.saldo}")
        
    def saca(self, valor):
        if valor <= self.saldo + 500:
            self.saldo = self.saldo - valor
        else:
            print("Saldo insuficiente")
            print(f"Saldo R${self.saldo}")

class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo):
        super().__init__(titular, saldo)

    def render_juros(self,juros):
        self.juros = juros
        self.juros = self.saldo * 0.005
        self.saldo = self.saldo + self.juros

    def extrato(self):
        print("Conta Poupança")
        print(f"Titular: {self.titular}")
        print(f"Saldo: R${self.saldo}")
        print(f"Juros: R${self.juros}")
        


ContaCorrente = ContaCorrente("Eduardo", 1)
ContaPoupanca = ContaPoupanca("Eduardo", 5000000)

ContaCorrente.saca(502)
ContaPoupanca.render_juros(0.005)

ContaCorrente.extrato()
print()
ContaPoupanca.extrato()