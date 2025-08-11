from django.urls import path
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
    path('users/<int:pk>/edit/', views.UserUpdateView.as_view(), name='user_edit'),
    path('users/<int:pk>/delete/', views.UserDeleteView.as_view(), name='user_delete'),
    path('users/<int:pk>/password/', views.UserPasswordChangeView.as_view(), name='user_password_change'),
    
    # Configuración (Admin)
    path('settings/favicon/', views.FaviconChangeView.as_view(), name='favicon_change'),

    # CRUDs
    path('miembro/', views.MiembroListView.as_view(), name='miembro_list'),
    path('miembro/nuevo/', views.MiembroCreateView.as_view(), name='miembro_create'),
    path('miembro/<int:pk>/editar/', views.MiembroUpdateView.as_view(), name='miembro_update'),
    path('miembro/<int:pk>/borrar/', views.MiembroDeleteView.as_view(), name='miembro_delete'),

    path('transaccion/', views.TransaccionListView.as_view(), name='transaccion_list'),
    path('transaccion/nuevo/', views.TransaccionCreateView.as_view(), name='transaccion_create'),
    path('transaccion/<int:pk>/editar/', views.TransaccionUpdateView.as_view(), name='transaccion_update'),
    path('transaccion/<int:pk>/borrar/', views.TransaccionDeleteView.as_view(), name='transaccion_delete'),

    path('expediente/', views.ExpedienteListView.as_view(), name='expediente_list'),
    path('expediente/nuevo/', views.ExpedienteCreateView.as_view(), name='expediente_create'),
    path('expediente/<int:pk>/editar/', views.ExpedienteUpdateView.as_view(), name='expediente_update'),
    path('expediente/<int:pk>/borrar/', views.ExpedienteDeleteView.as_view(), name='expediente_delete'),
    path('expediente-proveedor-periodo/<int:pk>/delete_ajax/', views.ExpedienteProveedorPeriodoDeleteAjaxView.as_view(), name='expediente_proveedor_periodo_delete_ajax'),

    path('proveedor/', views.ProveedorListView.as_view(), name='proveedor_list'),
    path('proveedor/nuevo/', views.ProveedorCreateView.as_view(), name='proveedor_create'),
    path('proveedor/<int:pk>/editar/', views.ProveedorUpdateView.as_view(), name='proveedor_update'),
    path('proveedor/<int:pk>/borrar/', views.ProveedorDeleteView.as_view(), name='proveedor_delete'),

    path('certificado344/', views.Certificado344ListView.as_view(), name='certificado344_list'),
    path('certificado344/nuevo/', views.Certificado344CreateView.as_view(), name='certificado344_create'),
    path('certificado344/<int:pk>/editar/', views.Certificado344UpdateView.as_view(), name='certificado344_update'),
    path('certificado344/<int:pk>/borrar/', views.Certificado344DeleteView.as_view(), name='certificado344_delete'),

    path('organismo/', views.OrganismoListView.as_view(), name='organismo_list'),
    path('organismo/nuevo/', views.OrganismoCreateView.as_view(), name='organismo_create'),
    path('organismo/<int:pk>/editar/', views.OrganismoUpdateView.as_view(), name='organismo_update'),
    path('organismo/<int:pk>/borrar/', views.OrganismoDeleteView.as_view(), name='organismo_delete'),

    path('grupo/', views.GrupoListView.as_view(), name='grupo_list'),
    path('grupo/nuevo/', views.GrupoCreateView.as_view(), name='grupo_create'),
    path('grupo/<int:pk>/editar/', views.GrupoUpdateView.as_view(), name='grupo_update'),
    path('grupo/<int:pk>/borrar/', views.GrupoDeleteView.as_view(), name='grupo_delete'),

    path('rol/', views.RolListView.as_view(), name='rol_list'),
    path('rol/nuevo/', views.RolCreateView.as_view(), name='rol_create'),
    path('rol/<int:pk>/editar/', views.RolUpdateView.as_view(), name='rol_update'),
    path('rol/<int:pk>/borrar/', views.RolDeleteView.as_view(), name='rol_delete'),

    # URLs de Asistencia
    path('asistencia/registrar-rostro/', views.FacialRegistrationView.as_view(), name='facial_registration'),
    path('asistencia/fichar/', views.ClockInOutView.as_view(), name='clock_in_out'),
    path('asistencia/registros/', views.TimeRecordListView.as_view(), name='time_record_list'),
    path('asistencia/registros/exportar/', views.export_time_records_csv, name='export_time_records'),

    # URLs de API
    path('api/get_all_facial_data/', views.get_all_facial_data, name='get_all_facial_data'),
    path('api/record_attendance/', views.record_attendance, name='record_attendance'),
]