class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.__salario = salario

        if salario >= 0:
            self.__salario = self.__salario
        else:
            self.__salario = 0
            print("Salário invalido")

    def consultar_salario(self):
        print(f"Salário R$ {self.__salario}")

    def aumentar_salario(self, porcentagem):
        if porcentagem > 0:
            self.__salario = self.__salario + self.__salario * (porcentagem / 100)
        else:
            print("Porcentagem inválida")
            
funcionari = Funcionario("Roberto", 1500)

funcionari.aumentar_salario(1)
funcionari.consultar_salario()