
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm


User = get_user_model()


# ==========================================
# FORMULARIO DE REGISTRO DE USUARIOS
# ==========================================

class RegistroForm(UserCreationForm):

    first_name = forms.CharField(
        max_length=150,
        required=True,
        label="Nombre",
        widget=forms.TextInput(attrs={
            'class': 'campo',
            'placeholder': 'Ingresa tu nombre'
        })
    )

    email = forms.EmailField(
        required=True,
        label="Correo electrónico",
        widget=forms.EmailInput(attrs={
            'class': 'campo',
            'placeholder': 'ejemplo@correo.com'
        })
    )

    class Meta:
        model = User
        fields = (
            'username',
            'first_name',
            'email',
            'password1',
            'password2'
        )

        labels = {
            'username': 'Nombre de usuario',
        }

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'campo',
                'placeholder': 'Ingresa un nombre de usuario'
            }),
        }

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'Este correo electrónico ya está registrado.'
            )

        return email

    def save(self, commit=True):
        usuario = super().save(commit=False)

        usuario.first_name = self.cleaned_data['first_name']
        usuario.email = self.cleaned_data['email']

        if commit:
            usuario.save()

        return usuario


# ==========================================
# FORMULARIO DE PEDIDOS
# ==========================================

class PedidoForm(forms.Form):

    nombre_cliente = forms.CharField(
        max_length=150,
        label="Nombre completo",
        widget=forms.TextInput(attrs={
            'class': 'campo',
            'placeholder': 'Ingresa tu nombre completo'
        })
    )

    correo = forms.EmailField(
        label="Correo electrónico",
        widget=forms.EmailInput(attrs={
            'class': 'campo',
            'placeholder': 'ejemplo@correo.com'
        })
    )

    telefono = forms.CharField(
        max_length=20,
        label="Teléfono",
        widget=forms.TextInput(attrs={
            'class': 'campo',
            'placeholder': 'Ingresa tu teléfono'
        })
    )

    cantidad = forms.IntegerField(
        min_value=1,
        max_value=5,
        label="Cantidad de unidades",
        widget=forms.NumberInput(attrs={
            'class': 'campo',
            'min': 1,
            'max': 5
        })
    )
