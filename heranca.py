#Herança Simples
class Veiculo:
    def __init__(self, cor, placa, numero_rodas):
        self.cor = cor
        self.placa = placa
        self.numero_rodas = numero_rodas

    def ligar_motor(self):
        print("Ligando o mottor")

    def __str__(self):
        return f"{self.__class__.__name__}: {', '.join{[f"{chave} = {valor}" for chave, valor in self.__dict__.items()]}"}
class Motocicleta(Veiculo):
    pass


class Carro(Veiculo):
    pass

class Caminhao(Veiculo):
    def __init__(self, cor, placa, numero_rodas, carregado):
        super().__init__(cor, placa, numero_rodas)
        self.carregado = carregado

    def esta_carregado(self):
        print(f"('Sim if self.carregado else 'Não') estou carregado")

moto = Motocicleta("preta", "abc1234", 2)
moto.ligar_motor()

carro = Carro("braanco", "xde0098", 4)
carro.ligar_motor()

caminhao = Caminhao("roxo", "gfd8712", 8)
caminhao.ligar_motor()