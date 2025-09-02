class Cachorro:
    def __init__(self, nome, peso, raca, cor):
        self.__nome = nome
        self.__raça = raca
        self.__peso = peso
        self.__cor = cor
    
    def latir(self):
        print("Au au")

    def getNome(self):
        return self.nome
    
    def getPeso(self):
        return self.peso
    
    def getRaca(self):
        return self.raca
    
    def getCor(self):
        return self.cor
    
class Gato:
    def __init__(self, nome, peso, raca, cor):
        self.__nome = nome
        self.__peso = peso
        self.__raca = raca
        self.__cor = cor

    def miar(self):
        print("Miau miau")

    def getNome(self):
        return self.nome
    
    def getPeso(self):
        return self.peso
    
    def getRaca(self):
        return self.raca
    
    def getCor(self):
        return self.cor
    
    def setNome(self, nome):
        self.nome = nome
        return self.nome
    
class Leao:
    def __init__(self, nome, peso, raca, cor):
        self.__nome = nome
        self.__peso = peso
        self.__raca = raca
        self.__cor = cor

    def Rugir(self):
        print("Argh Argh")

    def getNome(self):
        return self.nome
    
    def getPeso(self):
        return self.peso
    
    def getRaca(self):
        return self.raca
    
    def getCor(self):
        return self.cor
    
    def setNome(self, nome):
        self.nome = nome
        return self.nome