
from rest_framework import serializers

from .models import Categoria, Juego, Pedido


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


# ==========================================
# SERIALIZER DE PEDIDOS
# ==========================================

class PedidoSerializer(serializers.ModelSerializer):

    juego_nombre = serializers.CharField(
        source='juego.nombre',
        read_only=True
    )

    total = serializers.SerializerMethodField()

    class Meta:
        model = Pedido

        fields = [
            'id',
            'codigo',
            'juego',
            'juego_nombre',
            'nombre_cliente',
            'correo',
            'telefono',
            'cantidad',
            'precio_unitario',
            'total',
            'fecha_pedido',
        ]

        read_only_fields = [
            'id',
            'codigo',
            'nombre_cliente',
            'correo',
            'precio_unitario',
            'fecha_pedido',
        ]

    def get_total(self, obj):
        return obj.total

    def validate_juego(self, juego):

        if not juego.disponible:
            raise serializers.ValidationError(
                'Este juego no está disponible.'
            )

        return juego

    def validate_cantidad(self, cantidad):

        if cantidad < 1 or cantidad > 5:
            raise serializers.ValidationError(
                'La cantidad debe estar entre 1 y 5.'
            )

        return cantidad

# ==========================================
# SERIALIZER DE JUEGOS PARA STAFF
# ==========================================

class JuegoStaffSerializer(serializers.ModelSerializer):

    class Meta:
        model = Juego

        fields = [
            'id',
            'categoria',
            'nombre',
            'descripcion',
            'imagen',
            'precio',
            'cantidad_jugadores',
            'edad_minima',
            'stock',
            'disponible',
        ]

        read_only_fields = ['id']
