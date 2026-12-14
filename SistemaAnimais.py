class animais:
    def __init__(self, nome, idade):
        self.nome = nome 
        self.idade = idade
    
    def emitir_som(self):
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade}")

class cachorro(animais):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)

    def emitir_som(self):
        print("Au au!")

class gato(animais):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)

    def emitir_som(self):
        print("Miau Miau!")
    

class calopcita(animais):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)

    def emitir_som(self):
        print("Piu piu!")

cachorro = cachorro("Cachorro", 5)
gato = gato("Gato", 6)
calopcita = calopcita("Calopcita", 2)

cachorro.emitir_som()
gato.emitir_som()
calopcita.emitir_som()

