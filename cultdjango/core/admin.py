from django.contrib import admin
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
class FacialDataAdmin(admin.ModelAdmin):
    list_display = ('user', 'dni', 'fecha_nacimiento', 'grupo', 'lugar')
    search_fields = ('user__username', 'dni')
    list_filter = ('grupo',)
    raw_id_fields = ('user', 'grupo')

admin.site.register(FacialData, FacialDataAdmin)
admin.site.register(TimeRecord)
