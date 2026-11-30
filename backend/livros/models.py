from django.db import models

# Create your models here.
class Livro(models.Model):
    GENERO_CHOICES = [
        ('FICCAO', 'Ficcao'),
        ('TECNICO','Tecnico'),
        ('DIDATICO','Didatico'),

    ]


    titulo = models.CharField(max_length=150)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=8, choices=GENERO_CHOICES)
    ano_publicacao = models.IntegerField()

    def __str__(self):
        return self.titulo


    