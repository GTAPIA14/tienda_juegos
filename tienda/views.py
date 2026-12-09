from rest_framework import generics
from rest_framework.permissions import AllowAny
from django.db.models import Q

from .serializers import CategoriaSerializer, JuegoSerializer
from django.shortcuts import render, get_object_or_404, redirect
from django.db import transaction
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .models import Juego, Categoria, Pedido
from .forms import PedidoForm, RegistroForm


# ==========================================
# REGISTRO DE USUARIOS
# ==========================================

def registro(request):

    if request.user.is_authenticated:
        return redirect('inicio')

    form = RegistroForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():

        form.save()

        return redirect('login')

    contexto = {
        'form': form
    }

    return render(
        request,
        'tienda/registro.html',
        contexto
    )


# ==========================================
# INICIO DE SESION
# ==========================================

def iniciar_sesion(request):

    siguiente = request.POST.get('next') or request.GET.get('next')

    if request.user.is_authenticated:

        if siguiente and url_has_allowed_host_and_scheme(
            siguiente,
            allowed_hosts={request.get_host()}
        ):
            return redirect(siguiente)

        return redirect('inicio')

    form = AuthenticationForm(
        request,
        data=request.POST or None
    )

    if request.method == 'POST' and form.is_valid():

        usuario = form.get_user()

        login(request, usuario)

        if siguiente and url_has_allowed_host_and_scheme(
            siguiente,
            allowed_hosts={request.get_host()}
        ):
            return redirect(siguiente)

        return redirect('inicio')

    contexto = {
        'form': form,
        'next': siguiente,
    }

    return render(
        request,
        'tienda/login.html',
        contexto
    )


# ==========================================
# CIERRE DE SESION
# ==========================================

@require_POST
def cerrar_sesion(request):

    logout(request)

    return redirect('inicio')


# ==========================================
# CATALOGO PUBLICO
# ==========================================

def inicio(request):

    juegos = Juego.objects.filter(disponible=True)

    busqueda = request.GET.get('buscar', '')
    categoria_id = request.GET.get('categoria', '')

    if busqueda:
        juegos = juegos.filter(nombre__icontains=busqueda)

    if categoria_id:
        juegos = juegos.filter(categoria_id=categoria_id)

    categorias = Categoria.objects.all()

    contexto = {
        'juegos': juegos,
        'categorias': categorias,
        'busqueda': busqueda,
        'categoria_seleccionada': categoria_id,
    }

    return render(
        request,
        'tienda/inicio.html',
        contexto
    )


# ==========================================
# DETALLE Y FORMULARIO DE PEDIDO
# ==========================================

@login_required(login_url='login')
def detalle_juego(request, juego_id):

    juego = get_object_or_404(
        Juego,
        id=juego_id,
        disponible=True
    )

    form = PedidoForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():

        cantidad = form.cleaned_data['cantidad']

        with transaction.atomic():

            juego_actual = get_object_or_404(
                Juego.objects.select_for_update(),
                id=juego_id,
                disponible=True
            )

            if juego_actual.stock == 0:

                form.add_error(
                    'cantidad',
                    'Este juego se encuentra agotado.'
                )

            elif cantidad > juego_actual.stock:

                form.add_error(
                    'cantidad',
                    f'Solo quedan {juego_actual.stock} unidades disponibles.'
                )

            else:

                pedido = Pedido.objects.create(
                    usuario=request.user,
                    juego=juego_actual,
                    nombre_cliente=(
                        request.user.get_full_name()
                        or request.user.username
                    ),
                    correo=request.user.email,
                    telefono=form.cleaned_data['telefono'],
                    cantidad=cantidad,
                    precio_unitario=juego_actual.precio
                )

                juego_actual.stock -= cantidad

                juego_actual.save(
                    update_fields=['stock']
                )

                return redirect(
                    'comprobante',
                    codigo=pedido.codigo
                )

        juego.refresh_from_db()

    contexto = {
        'juego': juego,
        'form': form
    }

    return render(
        request,
        'tienda/detalle.html',
        contexto
    )

# ==========================================
# MIS PEDIDOS
# ==========================================

@login_required(login_url='login')
def mis_pedidos(request):

    pedidos = Pedido.objects.filter(
        usuario=request.user
    ).select_related(
        'juego'
    ).order_by(
        '-fecha_pedido'
    )

    contexto = {
        'pedidos': pedidos
    }

    return render(
        request,
        'tienda/mis_pedidos.html',
        contexto
    )   

# ==========================================
# COMPROBANTE DEL PEDIDO
# ==========================================

@login_required(login_url='login')
def comprobante(request, codigo):

    pedido = get_object_or_404(
        Pedido,
        codigo=codigo,
        usuario=request.user
    )

    contexto = {
        'pedido': pedido,
        'total': pedido.total,
    }

    return render(
        request,
        'tienda/comprobante.html',
        contexto
    )
# ==========================================
# API REST PUBLICA
# ==========================================


# LISTAR CATEGORIAS
class CategoriaAPIView(generics.ListAPIView):

    queryset = Categoria.objects.all()

    serializer_class = CategoriaSerializer

    permission_classes = [AllowAny]


# LISTAR JUEGOS Y FILTRAR
class JuegoListAPIView(generics.ListAPIView):

    serializer_class = JuegoSerializer

    permission_classes = [AllowAny]

    def get_queryset(self):

        juegos = Juego.objects.filter(
            disponible=True
        ).select_related(
            'categoria'
        )

        categoria_id = self.request.query_params.get('categoria')

        busqueda = self.request.query_params.get('buscar')

        if categoria_id:
            juegos = juegos.filter(
                categoria_id=categoria_id
            )

        if busqueda:
            juegos = juegos.filter(
                Q(nombre__icontains=busqueda) |
                Q(descripcion__icontains=busqueda)
            )

        return juegos


# DETALLE DE UN JUEGO
class JuegoDetailAPIView(generics.RetrieveAPIView):

    queryset = Juego.objects.filter(
        disponible=True
    ).select_related('categoria')

    serializer_class = JuegoSerializer

    permission_classes = [AllowAny]