from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from django.urls import path
from . import views

urlpatterns = [

    # Catalogo
    path('', views.inicio, name='inicio'),

    # Registro e inicio de sesion
    path('registro/', views.registro, name='registro'),
    path('login/', views.iniciar_sesion, name='login'),
    path('logout/', views.cerrar_sesion, name='logout'),

    # Juegos
    path(
        'juego/<int:juego_id>/',
        views.detalle_juego,
        name='detalle_juego'
    ),

    # Mis pedidos
    path(
        'mis-pedidos/',
        views.mis_pedidos,
        name='mis_pedidos'
    ),

    # Comprobantes
    path(
        'comprobante/<str:codigo>/',
        views.comprobante,
        name='comprobante'
    ),
        # API REST PUBLICA
    path(
        'api/categorias/',
        views.CategoriaAPIView.as_view(),
        name='api_categorias'
    ),

    path(
        'api/juegos/',
        views.JuegoListAPIView.as_view(),
        name='api_juegos'
    ),

    path(
        'api/juegos/<int:pk>/',
        views.JuegoDetailAPIView.as_view(),
        name='api_juego_detalle'
    ),
    # AUTENTICACION JWT
    path(
        'api/token/',
        TokenObtainPairView.as_view(),
        name='token_obtener'
    ),

    path(
        'api/token/refresh/',
        TokenRefreshView.as_view(),
        name='token_renovar'
    ),
    # API PRIVADA - PEDIDOS

    path(
        'api/pedidos/',
        views.PedidoListCreateAPIView.as_view(),
        name='api_pedidos'
    ),

    path(
        'api/pedidos/<int:pk>/',
        views.PedidoDetailAPIView.as_view(),
        name='api_pedido_detalle'
    ),
]
