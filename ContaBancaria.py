class ContaBancaria:
    def __init__(self, cliente, saldo):
        self.cliente = cliente
        self.__saldo = saldo

    def depositar(self, valor):
        if valor > 0: 
            self.__saldo = self.__saldo + self.valor
            print("Depósito realizado")
        else:
            print("Valor inválido")

    def saque(self, valor):
        self.valor = valor
        if valor > self.__saldo:
            print("Saldo insuficiente")
            print("Nenhum saque feito")
        else:
            self.__saldo = self.__saldo - valor
            print("Saque realizado")

    def cansultar_conta(self):
        print(f"Cliente {self.cliente}")
        print(f"Saldo R$ {self.__saldo}")

conta = ContaBancaria("Alex", 0)

print("Notificação de depósito")
conta.depositar(1)
print()
print("Notificação de saque")
conta.saque(1)
print()
print("===EXTRATO===")
conta.cansultar_conta()