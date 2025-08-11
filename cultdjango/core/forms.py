from django import forms
from django.contrib.auth.forms import UserCreationForm, SetPasswordForm
from django.forms import inlineformset_factory # Import inlineformset_factory
from .models import (
    CustomUser, SiteSettings, Miembro, Transaccion, Expediente, 
    Proveedor, Certificado344, Organismo, Grupo, Rol, ExpedienteProveedorPeriodo # Import new model
)
import json
import datetime

SPANISH_MONTH_NAMES = {
    1: "Enero", 2: "Febrero", 3: "Marzo", 4: "Abril", 5: "Mayo", 6: "Junio",
    7: "Julio", 8: "Agosto", 9: "Septiembre", 10: "Octubre", 11: "Noviembre", 12: "Diciembre"
}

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

# New form for ExpedienteProveedorPeriodo
class ExpedienteProveedorPeriodoForm(forms.ModelForm):
    periodo_tipo = forms.ChoiceField(
        choices=ExpedienteProveedorPeriodo.periodo_tipo.field.choices,
        required=False,
        label="Tipo de Período"
    )
    periodo_mes_choice = forms.ChoiceField(
        required=False,
        label="Mes",
        choices=[], # Populated in __init__
    )
    periodo_año_choice = forms.ChoiceField(
        required=False,
        label="Año",
        choices=[], # Populated in __init__
    )
    periodo_fecha_exacta = forms.DateField(
        required=False,
        label="Fecha Exacta",
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    periodo_fecha_inicio = forms.DateField(
        required=False,
        label="Fecha de Inicio (Rango)",
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    periodo_fecha_fin = forms.DateField(
        required=False,
        label="Fecha de Fin (Rango)",
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    periodo_fechas_multiples = forms.CharField(
        required=False,
        label="Múltiples Fechas (YYYY-MM-DD, YYYY-MM-DD, ...)",
        widget=forms.Textarea(attrs={'rows': 3})
    )
    monto = forms.DecimalField(
        required=False,
        label="Monto",
        max_digits=10,
        decimal_places=2,
        localize=True # This will use locale-aware formatting for display
    )

    class Meta:
        model = ExpedienteProveedorPeriodo
        fields = [
            'proveedor', 'periodo_tipo', 'periodo_mes_choice', 'periodo_año_choice',
            'periodo_fecha_exacta', 'periodo_fecha_inicio', 'periodo_fecha_fin',
            'periodo_fechas_multiples', 'monto'
        ]

    def clean(self):
        cleaned_data = super().clean()
        print(f"ExpedienteProveedorPeriodoForm - clean method - proveedor: {cleaned_data.get('proveedor')}") # Debugging line
        periodo_tipo = cleaned_data.get('periodo_tipo')
        periodo_mes_choice = cleaned_data.get('periodo_mes_choice')
        periodo_año_choice = cleaned_data.get('periodo_año_choice')
        periodo_fecha_exacta = cleaned_data.get('periodo_fecha_exacta')
        periodo_fecha_inicio = cleaned_data.get('periodo_fecha_inicio')
        periodo_fecha_fin = cleaned_data.get('periodo_fecha_fin')
        periodo_fechas_multiples = cleaned_data.get('periodo_fechas_multiples')

        # Clear out fields that are not relevant for the selected periodo_tipo
        if periodo_tipo == 'month':
            cleaned_data['periodo_fecha_exacta'] = None
            cleaned_data['periodo_fecha_inicio'] = None
            cleaned_data['periodo_fecha_fin'] = None
            cleaned_data['periodo_fechas_multiples'] = None
            if not periodo_mes_choice or not periodo_año_choice:
                self.add_error('periodo_mes_choice', 'Mes y Año son requeridos para el tipo "Mes".')
            else:
                cleaned_data['periodo_mes'] = f"{periodo_año_choice}-{int(periodo_mes_choice):02d}"
        elif periodo_tipo == 'exact_date':
            cleaned_data['periodo_mes'] = None
            cleaned_data['periodo_fecha_exacta'] = None
            cleaned_data['periodo_fecha_inicio'] = None
            cleaned_data['periodo_fecha_fin'] = None
            cleaned_data['periodo_fechas_multiples'] = None
            if not periodo_fecha_exacta:
                self.add_error('periodo_fecha_exacta', 'Este campo es requerido para el tipo "Fecha Exacta".')
        elif periodo_tipo == 'period_range':
            cleaned_data['periodo_mes'] = None
            cleaned_data['periodo_fecha_exacta'] = None
            cleaned_data['periodo_fechas_multiples'] = None
            if not periodo_fecha_inicio:
                self.add_error('periodo_fecha_inicio', 'Este campo es requerido para el tipo "Rango de Fechas".')
            if not periodo_fecha_fin:
                self.add_error('periodo_fecha_fin', 'Este campo es requerido para el tipo "Rango de Fechas".')
            if periodo_fecha_inicio and periodo_fecha_fin and periodo_fecha_inicio > periodo_fecha_fin:
                self.add_error('periodo_fecha_fin', 'La fecha de fin no puede ser anterior a la fecha de inicio.')
        elif periodo_tipo == 'multiple_dates':
            cleaned_data['periodo_mes'] = None
            cleaned_data['periodo_fecha_exacta'] = None
            cleaned_data['periodo_fecha_inicio'] = None
            cleaned_data['periodo_fecha_fin'] = None
            if periodo_fechas_multiples:
                try:
                    dates_list = [d.strip() for d in periodo_fechas_multiples.split(',') if d.strip()]
                    for date_str in dates_list:
                        forms.DateField().to_python(date_str)
                    cleaned_data['periodo_fechas_multiples'] = json.dumps(dates_list)
                except forms.ValidationError:
                    self.add_error('periodo_fechas_multiples', 'Formato de fecha(s) inválido. Use YYYY-MM-DD y separe con comas.')
                except Exception:
                    self.add_error('periodo_fechas_multiples', 'Error al procesar las fechas múltiples.')
            else:
                self.add_error('periodo_fechas_multiples', 'Este campo es requerido para el tipo "Múltiples Fechas".')
        else:
            cleaned_data['periodo_mes'] = None # Ensure periodo_mes is cleared if not 'month' type

        return cleaned_data

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Populate month choices
        MONTH_CHOICES = [(str(i), SPANISH_MONTH_NAMES[i]) for i in range(1, 13)]
        self.fields['periodo_mes_choice'].choices = MONTH_CHOICES

        # Populate year choices (e.g., current year +/- 5 years)
        YEAR_CHOICES = [(str(year), str(year)) for year in range(datetime.date.today().year - 5, datetime.date.today().year + 6)]
        self.fields['periodo_año_choice'].choices = YEAR_CHOICES

        # Set default to current month and year if not already set
        if not self.initial.get('periodo_mes_choice') and not self.instance:
            self.initial['periodo_mes_choice'] = str(datetime.date.today().month)
        if not self.initial.get('periodo_año_choice') and not self.instance:
            self.initial['periodo_año_choice'] = str(datetime.date.today().year)

        if self.instance and self.instance.periodo_mes:
            try:
                year, month = map(int, self.instance.periodo_mes.split('-'))
                self.initial['periodo_mes_choice'] = str(month)
                self.initial['periodo_año_choice'] = str(year)
            except ValueError:
                pass # Handle cases where periodo_mes might be malformed

        if self.instance and self.instance.periodo_fechas_multiples:
            try:
                dates_list = json.loads(self.instance.periodo_fechas_multiples)
                self.initial['periodo_fechas_multiples'] = ", ".join(dates_list)
            except (json.JSONDecodeError, TypeError):
                self.initial['periodo_fechas_multiples'] = ""

# Modified ExpedienteForm
class ExpedienteForm(forms.ModelForm):
    class Meta:
        model = Expediente
        fields = [
            'organismo', 'año', 'numero', 'descripcion',
            'fecha_inicio', 'estado'
        ]
        widgets = {
            'fecha_inicio': forms.DateInput(attrs={'class': 'form-control'}), # Removed type='date'
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.fecha_inicio:
            self.fields['fecha_inicio'].widget.attrs['value'] = self.instance.fecha_inicio.isoformat()


# FormSet for ExpedienteProveedorPeriodo
ExpedienteProveedorPeriodoFormSet = inlineformset_factory(
    Expediente,
    ExpedienteProveedorPeriodo,
    form=ExpedienteProveedorPeriodoForm,
    extra=1, # Start with one empty form (to ensure management form is rendered)
    can_delete=True,
    # empty_permitted=True, # Removed this line
)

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

class RolForm(forms.ModelForm):
    class Meta:
        model = Rol
        fields = '__all__'

class FaviconChangeForm(forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = ['favicon']