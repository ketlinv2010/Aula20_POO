class Carro:
    def __init__(self, marcaCarro, modeloCarro, velociCarro):
        self.marca = marcaCarro
        self.modelo = modeloCarro
        self.velocidade = velociCarro
    
    def acelerar(self):
        self.velocidade += 10
    
    def frear(self):
        self.velocidade = 0

    def exibirVelocidade(self):
        print(f'Velocidade atual {self.velocidade} Km/h')


carro1 = Carro('Gol', 'Hb20', 100)
carro1.exibirVelocidade()
carro1.acelerar()
carro1.exibirVelocidade()
carro1.frear()
carro1.exibirVelocidade()
