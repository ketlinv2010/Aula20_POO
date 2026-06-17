class Aluno:
    def __init__(self, nomeDigitado, notaDigitada):
        self.nome = nomeDigitado
        self.nota = notaDigitada

    def mostrarNota(self):
        print(f'{self.nome} teve nota {self.nota}')

    def verificarAprovacao(self):
        if self.nota<7:
            print('Aluno reprovado')
        else:
            print('Aluno aprovado')

aluno = Aluno('Ketlin', 8)
aluno.mostrarNota()
aluno.verificarAprovacao()

