from django.db import models
from leitores.models import Leitor
from livros.models import Livro


class Emprestimo(models.Model):
    STATUS_CHOICES = [
        ('EMPRESTADO', 'Emprestado'),
        ('DEVOLVIDO', 'Devolvido'),
    ]

    data_emprestimo = models.DateField()
    data_devolucao = models.DateField()
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='EMPRESTADO'
    )

    #aqui professor eu queriq tentar aquela relacao 1 para n onde um leitor pode ter varios emprestimos, mas um emprestimo deve pertencer a apenas 1 leito
    leitor = models.ForeignKey(Leitor, on_delete=models.CASCADE)

#aqui um livro pode aparecer em varios emprestimos

    livro = models.ForeignKey(Livro, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.leitor.nome} - {self.livro.titulo}'