class Usuario:
    def __init__(self, nome_usuario, senha):
        self.nome_usuario = nome_usuario
        self.__senha = senha

    def alterar_senha(self, nova_senha):
        if len(nova_senha) >= 8:
            self.__senha = nova_senha
            print("Senha alterada com sucesso") 
        else:
            print("A senha deve possuir pelo menos 8 caracteres") 

    def verificar_senha(self, senha_digitada):
        if self.__senha == senha_digitada:
            print("Login realizado com sucesso") 
        else:
            print("Senha errada, tente novamente.") 


usuario = Usuario("Lucas", "12345678")
usuario.verificar_senha("12345678")
usuario.alterar_senha("abcdefgh")
usuario.verificar_senha("abcdefgh")