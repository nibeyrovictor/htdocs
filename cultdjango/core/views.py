from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import View, ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView, PasswordChangeView
from django.db.models import Sum
from django.contrib import messages
import json
import csv
import face_recognition
import numpy as np
from .models import *
from .forms import * # ExpedienteProveedorPeriodoFormSet is imported from here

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
    template_name = 'gestion/user_list.html'
    context_object_name = 'users'

class UserUpdateView(SuperuserRequiredMixin, UpdateView):
    model = CustomUser
    form_class = AdminUserEditForm
    template_name = 'gestion/user_form.html'
    success_url = reverse_lazy('user_list')

class UserDeleteView(SuperuserRequiredMixin, DeleteView):
    model = CustomUser
    template_name = 'gestion/user_confirm_delete.html'
    success_url = reverse_lazy('user_list')

class UserPasswordChangeView(SuperuserRequiredMixin, PasswordChangeView):
    template_name = 'gestion/user_password_change.html'
    success_url = reverse_lazy('user_list')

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

class ExpedienteListView(BaseListView):
    model = Expediente
    template_name = 'gestion/expediente_list.html'

    def get_queryset(self):
        queryset = super().get_queryset()
        organismo_id = self.request.GET.get('organismo')
        numero = self.request.GET.get('numero')
        año = self.request.GET.get('año')
        estado = self.request.GET.get('estado')
        orderby = self.request.GET.get('orderby')
        direction = self.request.GET.get('direction', 'asc')

        if organismo_id:
            queryset = queryset.filter(organismo_id=organismo_id)
        if numero:
            queryset = queryset.filter(numero__icontains=numero)
        if año:
            queryset = queryset.filter(año__icontains=año)
        if estado:
            queryset = queryset.filter(estado__icontains=estado)

        if orderby:
            if direction == 'desc':
                orderby = f'-{orderby}'
            queryset = queryset.order_by(orderby)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['organismos'] = Organismo.objects.all()
        context['orderby'] = self.request.GET.get('orderby', '')
        context['direction'] = self.request.GET.get('direction', 'asc')
        return context
class ExpedienteCreateView(BaseCreateView):
    model = Expediente
    form_class = ExpedienteForm
    template_name = 'gestion/expediente_form.html'

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['proveedor_periodo_formset'] = ExpedienteProveedorPeriodoFormSet(self.request.POST)
        else:
            data['proveedor_periodo_formset'] = ExpedienteProveedorPeriodoFormSet()
        return data

    def form_valid(self, form):
        proveedor_periodo_formset = ExpedienteProveedorPeriodoFormSet(self.request.POST) # Re-instantiate with POST data
        if proveedor_periodo_formset.is_valid():
            self.object = form.save() # Save the main Expediente instance
            proveedor_periodo_formset.instance = self.object # Associate formset with the saved instance
            proveedor_periodo_formset.save() # Save the formset instances
            return redirect('expediente_list')
        else:
            return self.render_to_response(self.get_context_data(form=form))

class ExpedienteUpdateView(BaseUpdateView):
    model = Expediente
    form_class = ExpedienteForm
    template_name = 'gestion/expediente_form.html'

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.object and self.object.fecha_inicio:
            data['fecha_inicio_value'] = self.object.fecha_inicio.isoformat()
        else:
            data['fecha_inicio_value'] = ''
        if self.request.POST:
            formset = ExpedienteProveedorPeriodoFormSet(self.request.POST, instance=self.object)
        else:
            formset = ExpedienteProveedorPeriodoFormSet(instance=self.object)
        data['proveedor_periodo_formset'] = formset
        
        
        
        return data

    def form_valid(self, form):
        # Manually update fecha_inicio and save
        self.object.fecha_inicio = form.cleaned_data['fecha_inicio']
        self.object.save() # Save the main Expediente instance

        # Reload the object from the database to ensure we have the latest data
        self.object.refresh_from_db()
        
        proveedor_periodo_formset = ExpedienteProveedorPeriodoFormSet(self.request.POST, instance=self.object) # Re-instantiate with POST data
        
        
        
        if proveedor_periodo_formset.is_valid(): # Re-validate formset
            
            
            proveedor_periodo_formset.instance = self.object # Associate formset with the saved instance
            proveedor_periodo_formset.save()
            return redirect('expediente_list')
        else:
            return self.render_to_response(self.get_context_data(form=form))
class ExpedienteDeleteView(BaseDeleteView): model = Expediente

class ExpedienteProveedorPeriodoDeleteAjaxView(LoginRequiredMixin, View):
    def post(self, request, pk, *args, **kwargs):
        try:
            instance = ExpedienteProveedorPeriodo.objects.get(pk=pk) # Changed from get_object_or_404
            instance.delete()
            return JsonResponse({'status': 'success', 'message': 'Item deleted successfully.'})
        except ExpedienteProveedorPeriodo.DoesNotExist:
            return JsonResponse({'status': 'success', 'message': 'Item already deleted.'})
        except Exception as e:
            print(f"Error during ExpedienteProveedorPeriodo deletion: {e}") # Debugging line
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)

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

class RolListView(BaseListView): model = Rol; template_name = 'gestion/rol_list.html'; ordering = ['nombre']
class RolCreateView(BaseCreateView): model = Rol; form_class = RolForm
class RolUpdateView(BaseUpdateView): model = Rol; form_class = Rol
class RolDeleteView(BaseDeleteView): model = Rol

# Vistas de Reconocimiento Facial
class FacialRegistrationView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'gestion/facial_registration.html')

    def post(self, request):
        images = request.FILES.getlist('images')
        if not images:
            return JsonResponse({'status': 'error', 'message': 'No se han subido imágenes.'}, status=400)

        face_encodings = []
        for image_file in images:
            image = face_recognition.load_image_file(image_file)
            encodings = face_recognition.face_encodings(image)

            if encodings:
                # Asumimos una cara por imagen
                face_encodings.append(encodings[0].tolist())

        if not face_encodings:
            return JsonResponse({'status': 'error', 'message': 'No se detectaron caras en las imágenes.'}, status=400)

        user = request.user
        facial_data, created = FacialData.objects.get_or_create(user=user)
        
        # Obtenemos los descriptores existentes y añadimos los nuevos
        existing_descriptors = []
        if not created and facial_data.descriptors:
            existing_descriptors = json.loads(facial_data.descriptors)

        existing_descriptors.extend(face_encodings)
        facial_data.descriptors = json.dumps(existing_descriptors)
        facial_data.save()

        return JsonResponse({'status': 'success'})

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
