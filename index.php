<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Guía Interactiva Completa: Web App con Django</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/face-api.js@0.22.2/dist/face-api.min.js"></script>
    <style>
        body {
            font-family: 'Inter', sans-serif;
            background-color: #FDFBF7;
            color: #3D3D3D;
        }
        .sidebar-link.active {
            background-color: #E0E7FF;
            color: #3730A3;
            font-weight: 600;
        }
        .code-block {
            background-color: #282c34;
            color: #abb2bf;
            border-radius: 0.5rem;
            padding: 1rem;
            position: relative;
        }
        .copy-btn {
            position: absolute;
            top: 0.5rem;
            right: 0.5rem;
            background-color: #4A5568;
            color: white;
            border: none;
            padding: 0.25rem 0.5rem;
            border-radius: 0.25rem;
            cursor: pointer;
            font-size: 0.8rem;
            transition: background-color 0.2s;
        }
        .copy-btn:hover {
            background-color: #2D3748;
        }
        .file-tree {
            background-color: #f3f4f6;
            border-left: 3px solid #6366f1;
        }
        .file-tree pre {
            white-space: pre;
        }
        .content-section {
            display: none;
        }
        .content-section.active {
            display: block;
        }
        #video-container {
            position: relative;
            width: 100%;
            max-width: 720px;
            margin: auto;
            border: 1px solid #ccc;
        }
        #video-container canvas {
            position: absolute;
            top: 0;
            left: 0;
        }
    </style>
</head>
<body>

    <div class="flex h-screen">
        <aside id="sidebar" class="w-64 bg-gray-800 text-white flex-shrink-0 p-4 space-y-2 overflow-y-auto">
            <h1 class="text-2xl font-bold mb-6 border-b border-gray-600 pb-4">Guía Django</h1>
            <nav id="main-nav" class="space-y-1">
                <a href="#" class="sidebar-link block py-2 px-3 rounded-md hover:bg-gray-700" data-target="intro">Introducción</a>
                <a href="#" class="sidebar-link block py-2 px-3 rounded-md hover:bg-gray-700" data-target="estructura">1. Estructura del Proyecto</a>
                <a href="#" class="sidebar-link block py-2 px-3 rounded-md hover:bg-gray-700" data-target="configuracion">2. Configuración Inicial</a>
                <a href="#" class="sidebar-link block py-2 px-3 rounded-md hover:bg-gray-700" data-target="modelos">3. Modelos</a>
                <a href="#" class="sidebar-link block py-2 px-3 rounded-md hover:bg-gray-700" data-target="admin">4. Panel de Admin</a>
                <a href="#" class="sidebar-link block py-2 px-3 rounded-md hover:bg-gray-700" data-target="formularios">5. Formularios</a>
                <a href="#" class="sidebar-link block py-2 px-3 rounded-md hover:bg-gray-700" data-target="vistas">6. Vistas</a>
                <a href="#" class="sidebar-link block py-2 px-3 rounded-md hover:bg-gray-700" data-target="urls">7. URLs</a>
                <a href="#" class="sidebar-link block py-2 px-3 rounded-md hover:bg-gray-700" data-target="contexto">8. Menú Dinámico</a>
                <a href="#" class="sidebar-link block py-2 px-3 rounded-md hover:bg-gray-700" data-target="plantillas">9. Plantillas</a>
                <a href="#" class="sidebar-link block py-2 px-3 rounded-md hover:bg-gray-700" data-target="ejecucion">10. Ejecución</a>
            </nav>
        </aside>

        <main id="content-area" class="flex-1 p-6 md:p-10 overflow-y-auto">

            <section id="intro" class="content-section">
                <h2 class="text-3xl font-bold text-gray-800 mb-4">Guía Interactiva: Sistema de Gestión Integral con Reconocimiento Facial</h2>
                <p class="text-lg text-gray-600 mb-6">Esta es una guía completa para construir una aplicación web robusta con Django. Incluye un sistema de autenticación completo, gestión de roles y permisos, un menú dinámico, y módulos para administrar miembros, finanzas, expedientes, proveedores, certificados, organismos, grupos y un sistema de fichaje por reconocimiento facial.</p>
            </section>

            <section id="estructura" class="content-section">
                <h2 class="text-3xl font-bold text-gray-800 mb-4">1. Estructura del Proyecto</h2>
                <p class="text-lg text-gray-600 mb-6">La estructura de archivos se expande para incluir todas las plantillas de gestión.</p>
                <div class="file-tree p-4 rounded-lg">
                    <pre><code>mi_proyecto/
├── manage.py
├── media/
├── mi_proyecto/
│   ├── ...
├── core/
│   ├── static/
│   │   └── models/  &lt;-- Aquí van los modelos de face-api.js
│   ├── ...
└── templates/
    ├── base.html
    ├── dashboard.html
    ├── ...
    └── gestion/
        ├── ...
        └── form.html (Plantilla genérica para formularios)
        └── confirm_delete.html</code></pre>
                </div>
            </section>

            <section id="configuracion" class="content-section">
                 <h2 class="text-3xl font-bold text-gray-800 mb-4">2. Configuración Inicial</h2>
                <p class="text-lg text-gray-600 mb-6">No se requieren cambios en `settings.py` para las nuevas funcionalidades, pero es importante asegurarse de que la configuración de la base de datos y los archivos multimedia esté correctamente establecida.</p>
            </section>

            <section id="modelos" class="content-section">
                <h2 class="text-3xl font-bold text-gray-800 mb-4">3. Modelos</h2>
                <p class="text-lg text-gray-600 mb-6">Aquí se definen todas las entidades de la base de datos de nuestra aplicación. Hemos corregido el modelo `SiteSettings` añadiendo el método `load` que faltaba y hemos añadido la relación entre `Expediente` y `Organismo`.</p>
                 <h3 class="text-2xl font-semibold text-gray-700 mt-6 mb-2">core/models.py</h3>
                <div class="code-block">
                    <button class="copy-btn">Copiar</button>
                    <pre><code class="language-python">from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser
import json

class Modulo(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    url_path = models.CharField(max_length=200)

    def __str__(self):
        return self.nombre

class Rol(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    modulos = models.ManyToManyField(Modulo, blank=True)

    def __str__(self):
        return self.nombre

class CustomUser(AbstractUser):
    rol = models.ForeignKey(Rol, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.username

class SiteSettings(models.Model):
    favicon = models.ImageField(upload_to='favicons/', null=True, blank=True)

    def save(self, *args, **kwargs):
        self.pk = 1
        super(SiteSettings, self).save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

class Miembro(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    telefono = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    direccion = models.CharField(max_length=255, blank=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Transaccion(models.Model):
    TIPO_CHOICES = [('ingreso', 'Ingreso'), ('gasto', 'Gasto')]
    CATEGORIA_CHOICES = [('diezmo', 'Diezmo'), ('ofrenda', 'Ofrenda'), ('servicios', 'Servicios'), ('otro', 'Otro')]
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    descripcion = models.CharField(max_length=255)
    fecha = models.DateField()

    def __str__(self):
        return f"{self.get_tipo_display()}: {self.descripcion}"

class Organismo(models.Model):
    nombre = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return self.nombre

class Expediente(models.Model):
    organismo = models.ForeignKey(Organismo, on_delete=models.PROTECT)
    año = models.PositiveIntegerField(default=2024)
    numero = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField()
    fecha_inicio = models.DateField()
    estado = models.CharField(max_length=50, default='Abierto')

    def __str__(self):
        return self.numero

class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    cuit = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.nombre

class Certificado344(models.Model):
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE)
    numero_certificado = models.CharField(max_length=100, unique=True)
    fecha_emision = models.DateField()
    fecha_vencimiento = models.DateField()

    def __str__(self):
        return self.numero_certificado

class Grupo(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nombre

class FacialData(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='facial_data')
    descriptors = models.TextField()

    def __str__(self):
        return f"Datos faciales de {self.user.username}"

class TimeRecord(models.Model):
    TIPO_CHOICES = [('entrada', 'Entrada'), ('salida', 'Salida')]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='time_records')
    timestamp = models.DateTimeField(auto_now_add=True)
    record_type = models.CharField(max_length=10, choices=TIPO_CHOICES)

    def __str__(self):
        return f"{self.user.username} - {self.get_record_type_display()}"
</code></pre>
                </div>
            </section>

            <section id="admin" class="content-section">
                <h2 class="text-3xl font-bold text-gray-800 mb-4">4. Panel de Administración</h2>
                <p class="text-lg text-gray-600 mb-6">Registramos todos los modelos en el panel de admin para su gestión.</p>
                <h3 class="text-2xl font-semibold text-gray-700 mt-6 mb-2">core/admin.py</h3>
                <div class="code-block">
                    <button class="copy-btn">Copiar</button>
                    <pre><code class="language-python">from django.contrib import admin
from .models import (
    CustomUser, Rol, Modulo, SiteSettings, Miembro, Transaccion,
    Expediente, Proveedor, Certificado344, Organismo, Grupo,
    FacialData, TimeRecord
)

admin.site.register(CustomUser)
admin.site.register(Rol)
admin.site.register(Modulo)
admin.site.register(SiteSettings)
admin.site.register(Miembro)
admin.site.register(Transaccion)
admin.site.register(Expediente)
admin.site.register(Proveedor)
admin.site.register(Certificado344)
admin.site.register(Organismo)
admin.site.register(Grupo)
admin.site.register(FacialData)
admin.site.register(TimeRecord)
</code></pre>
                </div>
            </section>

            <section id="formularios" class="content-section">
                <h2 class="text-3xl font-bold text-gray-800 mb-4">5. Formularios</h2>
                 <p class="text-lg text-gray-600 mb-6">Creamos todos los formularios necesarios para la entrada de datos en la aplicación. Hemos modificado `ExpedienteForm` para la concatenación.</p>
                <h3 class="text-2xl font-semibold text-gray-700 mt-6 mb-2">core/forms.py</h3>
                <div class="code-block">
                    <button class="copy-btn">Copiar</button>
                    <pre><code class="language-python">from django import forms
from django.contrib.auth.forms import UserCreationForm, SetPasswordForm
from .models import (
    CustomUser, SiteSettings, Miembro, Transaccion, Expediente, 
    Proveedor, Certificado344, Organismo, Grupo
)

class RegistrationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ('email', 'first_name', 'last_name', 'rol')

class UserEditForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'email']

class AdminUserEditForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'first_name', 'last_name', 'email', 'rol', 'is_active', 'is_staff']

class AdminPasswordChangeForm(SetPasswordForm):
    class Meta:
        model = CustomUser
        fields = ['new_password1', 'new_password2']

class MiembroForm(forms.ModelForm):
    class Meta:
        model = Miembro
        fields = '__all__'
        widgets = {'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'})}

class TransaccionForm(forms.ModelForm):
    class Meta:
        model = Transaccion
        fields = '__all__'
        widgets = {'fecha': forms.DateInput(attrs={'type': 'date'})}

class ExpedienteForm(forms.ModelForm):
    numero_exp = forms.CharField(label="Número de Expediente")
    class Meta:
        model = Expediente
        fields = ['organismo', 'año', 'numero_exp', 'descripcion', 'fecha_inicio', 'estado']
        widgets = {'fecha_inicio': forms.DateInput(attrs={'type': 'date'})}

class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = '__all__'

class Certificado344Form(forms.ModelForm):
    class Meta:
        model = Certificado344
        fields = '__all__'
        widgets = {
            'fecha_emision': forms.DateInput(attrs={'type': 'date'}),
            'fecha_vencimiento': forms.DateInput(attrs={'type': 'date'}),
        }

class OrganismoForm(forms.ModelForm):
    class Meta:
        model = Organismo
        fields = '__all__'

class GrupoForm(forms.ModelForm):
    class Meta:
        model = Grupo
        fields = '__all__'

class FaviconChangeForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = ['favicon']
</code></pre>
                </div>
            </section>

            <section id="vistas" class="content-section">
                <h2 class="text-3xl font-bold text-gray-800 mb-4">6. Vistas</h2>
                <p class="text-lg text-gray-600 mb-6">Implementamos las vistas CRUD para todas las entidades y las vistas especiales para el reconocimiento facial. Hemos añadido la `FaviconChangeView` y mejorado el `DashboardView`. Hemos modificado `ExpedienteCreateView` para manejar la concatenación.</p>
                <h3 class="text-2xl font-semibold text-gray-700 mt-6 mb-2">core/views.py</h3>
                <div class="code-block">
                    <button class="copy-btn">Copiar</button>
                    <pre><code class="language-python">from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import View, ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView
from django.db.models import Sum
from django.contrib import messages
import json
import csv
from .models import *
from .forms import *

# Vistas de Autenticación y Usuarios
class RegistrationView(CreateView):
    model = CustomUser
    form_class = RegistrationForm
    template_name = 'register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        messages.success(self.request, '¡Registro exitoso! Ahora puedes iniciar sesión.')
        return super().form_valid(form)

class CustomLoginView(LoginView):
    template_name = 'login.html'

class ProfileEditView(LoginRequiredMixin, UpdateView):
    model = CustomUser
    form_class = UserEditForm
    template_name = 'profile_edit.html'
    success_url = reverse_lazy('dashboard')

    def get_object(self, queryset=None):
        return self.request.user

class SuperuserRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_superuser

class UserListView(SuperuserRequiredMixin, ListView):
    model = CustomUser
    template_name = 'user_list.html'
    context_object_name = 'users'

# Vistas CRUD genéricas
class BaseListView(LoginRequiredMixin, ListView):
    paginate_by = 15

class BaseCreateView(LoginRequiredMixin, CreateView):
    template_name = 'gestion/form.html'
    def get_success_url(self):
        return reverse_lazy(self.model._meta.model_name + '_list')

class BaseUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'gestion/form.html'
    def get_success_url(self):
        return reverse_lazy(self.model._meta.model_name + '_list')

class BaseDeleteView(LoginRequiredMixin, DeleteView):
    template_name = 'gestion/confirm_delete.html'
    def get_success_url(self):
        return reverse_lazy(self.model._meta.model_name + '_list')

# Vistas de la aplicación
class DashboardView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        total_miembros = Miembro.objects.filter(activo=True).count()
        ingresos = Transaccion.objects.filter(tipo='ingreso').aggregate(Sum('monto'))['monto__sum'] or 0
        gastos = Transaccion.objects.filter(tipo='gasto').aggregate(Sum('monto'))['monto__sum'] or 0
        context = {
            'total_miembros': total_miembros,
            'ingresos_totales': ingresos,
            'gastos_totales': gastos,
            'balance_total': ingresos - gastos,
        }
        return render(request, 'dashboard.html', context)

class FaviconChangeView(SuperuserRequiredMixin, UpdateView):
    model = SiteSettings
    form_class = FaviconChangeForm
    template_name = 'favicon_change.html'
    success_url = reverse_lazy('dashboard')

    def get_object(self, queryset=None):
        return SiteSettings.load()

# Vistas para cada modelo
class MiembroListView(BaseListView): model = Miembro; template_name = 'gestion/miembro_list.html'
class MiembroCreateView(BaseCreateView): model = Miembro; form_class = MiembroForm
class MiembroUpdateView(BaseUpdateView): model = Miembro; form_class = MiembroForm
class MiembroDeleteView(BaseDeleteView): model = Miembro

class TransaccionListView(BaseListView): model = Transaccion; template_name = 'gestion/transaccion_list.html'
class TransaccionCreateView(BaseCreateView): model = Transaccion; form_class = TransaccionForm
class TransaccionUpdateView(BaseUpdateView): model = Transaccion; form_class = TransaccionForm
class TransaccionDeleteView(BaseDeleteView): model = Transaccion

class ExpedienteListView(BaseListView): model = Expediente; template_name = 'gestion/expediente_list.html'
class ExpedienteCreateView(BaseCreateView):
    model = Expediente
    form_class = ExpedienteForm
    
    def form_valid(self, form):
        expediente = form.save(commit=False)
        organismo = form.cleaned_data['organismo']
        numero_exp = form.cleaned_data['numero_exp']
        año = form.cleaned_data['año']
        expediente.numero = f"{organismo.nombre}-{numero_exp}-{año}"
        expediente.save()
        return redirect('expediente_list')

class ExpedienteUpdateView(BaseUpdateView): model = Expediente; form_class = ExpedienteForm
class ExpedienteDeleteView(BaseDeleteView): model = Expediente

class ProveedorListView(BaseListView): model = Proveedor; template_name = 'gestion/proveedor_list.html'
class ProveedorCreateView(BaseCreateView): model = Proveedor; form_class = ProveedorForm
class ProveedorUpdateView(BaseUpdateView): model = Proveedor; form_class = ProveedorForm
class ProveedorDeleteView(BaseDeleteView): model = Proveedor

class Certificado344ListView(BaseListView): model = Certificado344; template_name = 'gestion/certificado344_list.html'
class Certificado344CreateView(BaseCreateView): model = Certificado344; form_class = Certificado344Form
class Certificado344UpdateView(BaseUpdateView): model = Certificado344; form_class = Certificado344Form
class Certificado344DeleteView(BaseDeleteView): model = Certificado344

class OrganismoListView(BaseListView): model = Organismo; template_name = 'gestion/organismo_list.html'
class OrganismoCreateView(BaseCreateView): model = Organismo; form_class = OrganismoForm
class OrganismoUpdateView(BaseUpdateView): model = Organismo; form_class = OrganismoForm
class OrganismoDeleteView(BaseDeleteView): model = Organismo

class GrupoListView(BaseListView): model = Grupo; template_name = 'gestion/grupo_list.html'
class GrupoCreateView(BaseCreateView): model = Grupo; form_class = GrupoForm
class GrupoUpdateView(BaseUpdateView): model = Grupo; form_class = GrupoForm
class GrupoDeleteView(BaseDeleteView): model = Grupo

# Vistas de Reconocimiento Facial
class FacialRegistrationView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'gestion/facial_registration.html')

@csrf_exempt
def save_facial_data(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user = request.user
        descriptors = data['descriptors']
        facial_data, created = FacialData.objects.get_or_create(user=user)
        facial_data.descriptors = json.dumps(descriptors)
        facial_data.save()
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error'}, status=400)

class ClockInOutView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'gestion/clock_in_out.html')

def get_all_facial_data(request):
    users_with_data = FacialData.objects.all()
    data = [{'label': fd.user.username, 'descriptors': json.loads(fd.descriptors)} for fd in users_with_data]
    return JsonResponse(data, safe=False)

@csrf_exempt
def record_attendance(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        try:
            user = CustomUser.objects.get(username=data.get('username'))
            TimeRecord.objects.create(user=user, record_type=data.get('type'))
            return JsonResponse({'status': 'success'})
        except CustomUser.DoesNotExist:
            return JsonResponse({'status': 'error'}, status=404)
    return JsonResponse({'status': 'error'}, status=400)

class TimeRecordListView(LoginRequiredMixin, ListView):
    model = TimeRecord
    template_name = 'gestion/time_record_list.html'
    context_object_name = 'records'
    ordering = ['-timestamp']

def export_time_records_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="registros_asistencia.csv"'
    writer = csv.writer(response)
    writer.writerow(['Usuario', 'Tipo', 'Fecha', 'Hora'])
    records = TimeRecord.objects.all().order_by('user__username', 'timestamp')
    for record in records:
        writer.writerow([record.user.username, record.get_record_type_display(), record.timestamp.strftime('%Y-%m-%d'), record.timestamp.strftime('%H:%M:%S')])
    return response
</code></pre>
                </div>
            </section>
            
            <section id="urls" class="content-section">
                <h2 class="text-3xl font-bold text-gray-800 mb-4">7. URLs</h2>
                <p class="text-lg text-gray-600 mb-6">Configuramos todas las rutas de la aplicación de forma explícita, incluyendo la ruta para `favicon_change`.</p>
                <h3 class="text-2xl font-semibold text-gray-700 mt-6 mb-2">core/urls.py</h3>
                <div class="code-block">
                    <button class="copy-btn">Copiar</button>
                    <pre><code class="language-python">from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    
    # Autenticación
    path('register/', views.RegistrationView.as_view(), name='register'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('profile/edit/', views.ProfileEditView.as_view(), name='profile_edit'),
    
    # Gestión de Usuarios (Admin)
    path('users/', views.UserListView.as_view(), name='user_list'),
    
    # Configuración (Admin)
    path('settings/favicon/', views.FaviconChangeView.as_view(), name='favicon_change'),

    # CRUDs
    path('miembro/', views.MiembroListView.as_view(), name='miembro_list'),
    path('miembro/nuevo/', views.MiembroCreateView.as_view(), name='miembro_create'),
    path('miembro/&lt;int:pk&gt;/editar/', views.MiembroUpdateView.as_view(), name='miembro_update'),
    path('miembro/&lt;int:pk&gt;/borrar/', views.MiembroDeleteView.as_view(), name='miembro_delete'),

    path('transaccion/', views.TransaccionListView.as_view(), name='transaccion_list'),
    path('transaccion/nuevo/', views.TransaccionCreateView.as_view(), name='transaccion_create'),
    path('transaccion/&lt;int:pk&gt;/editar/', views.TransaccionUpdateView.as_view(), name='transaccion_update'),
    path('transaccion/&lt;int:pk&gt;/borrar/', views.TransaccionDeleteView.as_view(), name='transaccion_delete'),

    path('expediente/', views.ExpedienteListView.as_view(), name='expediente_list'),
    path('expediente/nuevo/', views.ExpedienteCreateView.as_view(), name='expediente_create'),
    path('expediente/&lt;int:pk&gt;/editar/', views.ExpedienteUpdateView.as_view(), name='expediente_update'),
    path('expediente/&lt;int:pk&gt;/borrar/', views.ExpedienteDeleteView.as_view(), name='expediente_delete'),

    path('proveedor/', views.ProveedorListView.as_view(), name='proveedor_list'),
    path('proveedor/nuevo/', views.ProveedorCreateView.as_view(), name='proveedor_create'),
    path('proveedor/&lt;int:pk&gt;/editar/', views.ProveedorUpdateView.as_view(), name='proveedor_update'),
    path('proveedor/&lt;int:pk&gt;/borrar/', views.ProveedorDeleteView.as_view(), name='proveedor_delete'),

    path('certificado344/', views.Certificado344ListView.as_view(), name='certificado344_list'),
    path('certificado344/nuevo/', views.Certificado344CreateView.as_view(), name='certificado344_create'),
    path('certificado344/&lt;int:pk&gt;/editar/', views.Certificado344UpdateView.as_view(), name='certificado344_update'),
    path('certificado344/&lt;int:pk&gt;/borrar/', views.Certificado344DeleteView.as_view(), name='certificado344_delete'),

    path('organismo/', views.OrganismoListView.as_view(), name='organismo_list'),
    path('organismo/nuevo/', views.OrganismoCreateView.as_view(), name='organismo_create'),
    path('organismo/&lt;int:pk&gt;/editar/', views.OrganismoUpdateView.as_view(), name='organismo_update'),
    path('organismo/&lt;int:pk&gt;/borrar/', views.OrganismoDeleteView.as_view(), name='organismo_delete'),

    path('grupo/', views.GrupoListView.as_view(), name='grupo_list'),
    path('grupo/nuevo/', views.GrupoCreateView.as_view(), name='grupo_create'),
    path('grupo/&lt;int:pk&gt;/editar/', views.GrupoUpdateView.as_view(), name='grupo_update'),
    path('grupo/&lt;int:pk&gt;/borrar/', views.GrupoDeleteView.as_view(), name='grupo_delete'),

    # URLs de Asistencia
    path('asistencia/registrar-rostro/', views.FacialRegistrationView.as_view(), name='facial_registration'),
    path('asistencia/fichar/', views.ClockInOutView.as_view(), name='clock_in_out'),
    path('asistencia/registros/', views.TimeRecordListView.as_view(), name='time_record_list'),
    path('asistencia/registros/exportar/', views.export_time_records_csv, name='export_time_records'),

    # URLs de API
    path('api/save_facial_data/', views.save_facial_data, name='save_facial_data'),
    path('api/get_all_facial_data/', views.get_all_facial_data, name='get_all_facial_data'),
    path('api/record_attendance/', views.record_attendance, name='record_attendance'),
]</code></pre>
                </div>
            </section>

            <section id="contexto" class="content-section">
                <h2 class="text-3xl font-bold text-gray-800 mb-4">8. Menú Dinámico</h2>
                <p class="text-lg text-gray-600 mb-6">Este procesador de contexto inyecta el menú dinámico y la URL del favicon en todas las plantillas.</p>
                <h3 class="text-2xl font-semibold text-gray-700 mt-6 mb-2">core/context_processors.py</h3>
                <div class="code-block">
                    <button class="copy-btn">Copiar</button>
                    <pre><code class="language-python">from .models import Modulo, SiteSettings

def menu_context(request):
    dynamic_menu = []
    favicon_url = ''

    try:
        settings = SiteSettings.load()
        if settings.favicon:
            favicon_url = settings.favicon.url
    except SiteSettings.DoesNotExist:
        pass

    if request.user.is_authenticated:
        if request.user.is_superuser:
            dynamic_menu = Modulo.objects.all().order_by('nombre')
        elif request.user.rol:
            dynamic_menu = request.user.rol.modulos.all().order_by('nombre')

    return {
        'dynamic_menu_modules': dynamic_menu,
        'favicon_url': favicon_url
    }
</code></pre>
                </div>
            </section>

            <section id="plantillas" class="content-section">
                <h2 class="text-3xl font-bold text-gray-800 mb-4">9. Plantillas</h2>
                <p class="text-lg text-gray-600 mb-6">Aquí se muestran las plantillas clave con el código JavaScript necesario para el reconocimiento facial.</p>
                
                <h3 class="text-2xl font-semibold text-gray-700 mt-6 mb-2">templates/gestion/facial_registration.html</h3>
                <div class="code-block">
                    <button class="copy-btn">Copiar</button>
                    <pre><code class="language-html">{% extends "base.html" %}
{% block title %}Registro Facial{% endblock %}
{% block content %}
&lt;h1&gt;Registro de Rostro&lt;/h1&gt;
&lt;p&gt;Mire a la cámara y presione "Capturar Imagen" varias veces desde distintos ángulos.&lt;/p&gt;
&lt;div id="video-container" class="mb-3"&gt;
    &lt;video id="video" width="720" height="560" autoplay muted&gt;&lt;/video&gt;
&lt;/div&gt;
&lt;button id="capture" class="btn btn-primary"&gt;Capturar Imagen&lt;/button&gt;
&lt;button id="save" class="btn btn-success" disabled&gt;Guardar Registro&lt;/button&gt;
&lt;p&gt;Capturas: &lt;span id="capture-count"&gt;0&lt;/span&gt;&lt;/p&gt;
&lt;script&gt;
    const video = document.getElementById('video');
    const captureBtn = document.getElementById('capture');
    const saveBtn = document.getElementById('save');
    const captureCountSpan = document.getElementById('capture-count');
    let capturedDescriptors = [];

    Promise.all([
        faceapi.nets.tinyFaceDetector.loadFromUri('/static/models'),
        faceapi.nets.faceLandmark68Net.loadFromUri('/static/models'),
        faceapi.nets.faceRecognitionNet.loadFromUri('/static/models')
    ]).then(startVideo);

    function startVideo() {
        navigator.mediaDevices.getUserMedia({ video: {} })
            .then(stream => video.srcObject = stream)
            .catch(err => console.error(err));
    }

    captureBtn.addEventListener('click', async () => {
        const detections = await faceapi.detectSingleFace(video, new faceapi.TinyFaceDetectorOptions()).withFaceLandmarks().withFaceDescriptor();
        if (detections) {
            capturedDescriptors.push(detections.descriptor);
            captureCountSpan.innerText = capturedDescriptors.length;
            if (capturedDescriptors.length >= 3) {
                saveBtn.disabled = false;
            }
        } else {
            alert("No se detectó ningún rostro. Intente de nuevo.");
        }
    });

    saveBtn.addEventListener('click', () => {
        fetch('/api/save_facial_data/', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ descriptors: capturedDescriptors.map(d => Array.from(d)) })
        })
        .then(res => res.json())
        .then(data => {
            if (data.status === 'success') {
                alert('Registro facial guardado con éxito.');
                window.location.href = "{% url 'dashboard' %}";
            }
        });
    });
&lt;/script&gt;
{% endblock %}</code></pre>
                </div>
            </section>

            <section id="ejecucion" class="content-section">
                <h2 class="text-3xl font-bold text-gray-800 mb-4">10. Pasos Finales y Ejecución</h2>
                <p class="text-lg text-gray-600 mb-6">Para finalizar, aplica las migraciones y configura los nuevos módulos en el panel de administración. No olvides descargar los modelos de `face-api.js` y colocarlos en una carpeta `static/models` dentro de tu app `core`.</p>
                <h3 class="text-2xl font-semibold text-gray-700 mt-6 mb-2">Comandos finales</h3>
                <div class="code-block">
                    <button class="copy-btn">Copiar</button>
                    <pre><code class="language-bash">python manage.py makemigrations core
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver</code></pre>
                </div>
                 <h3 class="text-2xl font-semibold text-gray-700 mt-6 mb-2">Configuración de Módulos en el Admin</h3>
                 <div class="bg-green-100 border-l-4 border-green-500 text-green-700 p-4 rounded-md">
                    <p>Ve a <code class="bg-green-200 px-1 rounded">http://127.0.0.1:8000/admin/</code> y en "Modulos", crea entradas para cada nueva sección (Miembros, Finanzas, Expedientes, etc.) con sus respectivas URLs (ej. /miembros/, /finanzas/). Luego, asigna estos módulos a los roles deseados.</p>
                </div>
            </section>

        </main>
    </div>

    <script>
        document.addEventListener('DOMContentLoaded', function() {
            const navLinks = document.querySelectorAll('.sidebar-link');
            const contentSections = document.querySelectorAll('.content-section');
            
            function showSection(targetId) {
                contentSections.forEach(section => {
                    section.classList.remove('active');
                });
                const sectionToShow = document.getElementById(targetId);
                if(sectionToShow) {
                    sectionToShow.classList.add('active');
                }

                navLinks.forEach(link => {
                    link.classList.remove('active');
                    if (link.dataset.target === targetId) {
                        link.classList.add('active');
                    }
                });
            }

            navLinks.forEach(link => {
                link.addEventListener('click', function(e) {
                    e.preventDefault();
                    const targetId = this.dataset.target;
                    showSection(targetId);
                });
            });

            document.querySelectorAll('.copy-btn').forEach(button => {
                button.addEventListener('click', function() {
                    const code = this.nextElementSibling.querySelector('code').innerText;
                    navigator.clipboard.writeText(code).then(() => {
                        this.innerText = 'Copiado!';
                        setTimeout(() => { this.innerText = 'Copiar'; }, 2000);
                    });
                });
            });

            showSection('intro');
        });
    </script>
</body>
</html>
