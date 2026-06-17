class Loja:
    def __init__(self, nomeDigitado, precoDigitado, estoqueDigitado):
        self.nome = nomeDigitado
        self.preco = precoDigitado
        self.estoque = estoqueDigitado

    def adicionarEstoque(self, estoqueAtual):
        self.estoque+=estoqueAtual
    
    def vender(self, vendaDigitada):
        if self.estoque < vendaDigitada:
            print('Estoque insuficiente')
        else:
            self.estoque-=vendaDigitada
            print(f'O valor vendido foi: {self.preco*vendaDigitada}')


produto1 = Loja(50, 100)
produto1.adicionarEstoque(20)
produto1.vender(90)

    
