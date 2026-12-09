
from rest_framework import serializers

from .models import Categoria, Juego


# ==========================================
# SERIALIZER DE CATEGORIAS
# ==========================================

class CategoriaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Categoria
        fields = [
            'id',
            'nombre',
        ]


# ==========================================
# SERIALIZER DE JUEGOS
# ==========================================

class JuegoSerializer(serializers.ModelSerializer):

    categoria = serializers.StringRelatedField()

    imagen = serializers.SerializerMethodField()

    agotado = serializers.SerializerMethodField()

    class Meta:
        model = Juego

        fields = [
            'id',
            'nombre',
            'descripcion',
            'categoria',
            'imagen',
            'precio',
            'stock',
            'agotado',
            'cantidad_jugadores',
            'edad_minima',
        ]

    def get_imagen(self, obj):

        if obj.imagen:
            request = self.context.get('request')

            if request:
                return request.build_absolute_uri(obj.imagen.url)

            return obj.imagen.url

        return None

    def get_agotado(self, obj):

        return obj.stock == 0
