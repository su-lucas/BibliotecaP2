from rest_framework import serializers
from .models import Emprestimo


class EmprestimoSerializer(serializers.ModelSerializer):
    leitor_nome = serializers.CharField(
        source='leitor.nome', read_only=True
    )
    livro_titulo = serializers.CharField(
        source='livro.titulo', read_only=True
    )

    class Meta:
        model = Emprestimo
        fields = [
            'id',
            'data_emprestimo',
            'data_devolucao',
            'status',
            'leitor',
            'leitor_nome',
            'livro',
            'livro_titulo',
        ]

    def validate(self, dados):
        data_emprestimo = dados.get('data_emprestimo')
        data_devolucao = dados.get('data_devolucao')

        if self.instance is not None:
            data_emprestimo = dados.get(
                'data_emprestimo', self.instance.data_emprestimo
            )
            data_devolucao = dados.get(
                'data_devolucao', self.instance.data_devolucao
            )

        if data_devolucao <= data_emprestimo:
            raise serializers.ValidationError(
                'a data para devolver deve vir depois de fazer o emprestimo'
            )
        return dados