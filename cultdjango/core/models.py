from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser
import json

class Modulo(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    url_path = models.CharField(max_length=200, blank=True, null=True) # Can be blank for parent menus
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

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
    codigo = models.CharField(max_length=50, unique=True, null=True, blank=True)
    nombre = models.CharField(max_length=150, unique=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"

class Expediente(models.Model):
    organismo = models.ForeignKey(Organismo, null=True, on_delete=models.PROTECT)
    # Removed proveedor and periodo_ fields from here
    año = models.PositiveIntegerField(default=2024)
    numero = models.CharField(max_length=100, unique=True, null=True, blank=True)
    descripcion = models.TextField(null=True)
    fecha_inicio = models.DateField(null=True)
    estado = models.CharField(max_length=50, default='Abierto')

    def __str__(self):
        return self.numero or ''

class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    cuit = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.nombre

# New intermediate model
class ExpedienteProveedorPeriodo(models.Model):
    expediente = models.ForeignKey(Expediente, on_delete=models.CASCADE, related_name='proveedores_periodos')
    proveedor = models.ForeignKey(Proveedor, on_delete=models.PROTECT)
    periodo_tipo = models.CharField(max_length=20, null=True, blank=True, choices=[
        ('month', 'Mes'),
        ('exact_date', 'Fecha Exacta'),
        ('period_range', 'Rango de Fechas'),
        ('multiple_dates', 'Múltiples Fechas'),
    ])
    periodo_mes = models.CharField(max_length=7, null=True, blank=True) # YYYY-MM
    periodo_fecha_exacta = models.DateField(null=True, blank=True)
    periodo_fecha_inicio = models.DateField(null=True, blank=True)
    periodo_fecha_fin = models.DateField(null=True, blank=True)
    periodo_fechas_multiples = models.JSONField(null=True, blank=True) # Stores a list of dates as strings
    monto = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True) # Changed max_digits to 12

    class Meta:
        # Removed unique_together = ('expediente', 'proveedor')
        pass # No unique_together constraint

    def __str__(self):
        return f"{self.expediente.numero} - {self.proveedor.nombre}"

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
    # New fields
    dni = models.CharField(max_length=20, unique=True, null=True, blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    grupo = models.ForeignKey(Grupo, on_delete=models.SET_NULL, null=True, blank=True)
    lugar = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"Datos faciales de {self.user.username}"

class TimeRecord(models.Model):
    TIPO_CHOICES = [('entrada', 'Entrada'), ('salida', 'Salida')]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='time_records')
    timestamp = models.DateTimeField(auto_now_add=True)
    record_type = models.CharField(max_length=10, choices=TIPO_CHOICES)

    def __str__(self):
        return f"{self.user.username} - {self.get_tipo_display()}"