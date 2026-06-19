from django.db import models

class Selecao(models.Model):
    selecao = models.CharField(max_length=200)
    def __str__(self):
        return self.selecao

    class Meta:
        verbose_name = "Seleção"
        verbose_name_plural = "Seleções"

class Jogadores(models.Model):
    nome = models.CharField(max_length=200)
    idade = models.IntegerField(null=True)
    altura = models.FloatField(null=True)
    peso = models.FloatField(null=True)
    time_atual = models.CharField(max_length=200, null=True)
    cidade = models.CharField(max_length=200, null=True)

    selecao = models.ForeignKey(Selecao, on_delete=models.CASCADE, blank=True, null=True)
    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Jogador"
        verbose_name_plural = "Jogadores"



class Partidas(models.Model):
    partida = models.CharField(max_length=200)

    selecao1 = models.ManyToManyField(Selecao, blank=True, related_name='mandante')
    selecao2 = models.ManyToManyField(Selecao, blank=True, related_name='visitante')
    def __str__(self):
        return f'{self.selecao1} x {self.selecao2}'

    class Meta:
        verbose_name = "Partida"
        verbose_name_plural = "Partidas"