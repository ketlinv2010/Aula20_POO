class Celular:
    def __init__(self, marcaCelular, modeloCelular, bateriaCalular):
        self.marca = marcaCelular
        self.modelo = modeloCelular
        self.bateria = bateriaCalular
    
    def ligar(self):
        print('Celular ligado!')
        self.bateria-=10
    
    def carregar(self):
        if self.bateria == 100:
            print('Bateria cheia!')
        elif self.bateria>100:
            print('A bateria não pode ultrapassar 100%')
        else:
            self.bateria+=100
    def exibir(self):
        print(f'Celular {self.modelo} está com bateria {self.bateria}')
    
celular1 = Celular('Xiomi', 'Poco x7 pro', 50)
celular1.exibir()
celular1.ligar()
celular1.exibir
celular1.carregar()
celular1.exibir()