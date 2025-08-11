from .models import Modulo, SiteSettings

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
            dynamic_menu = Modulo.objects.filter(parent__isnull=True).prefetch_related('children')
        elif request.user.rol:
            dynamic_menu = request.user.rol.modulos.filter(parent__isnull=True).prefetch_related('children')

    return {
        'dynamic_menu_modules': dynamic_menu,
        'favicon_url': favicon_url
    }
