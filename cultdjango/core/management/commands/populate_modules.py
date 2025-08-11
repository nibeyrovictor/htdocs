import os
from django.core.management.base import BaseCommand
from django.conf import settings
from core.models import Modulo
from django.urls import reverse, NoReverseMatch

class Command(BaseCommand):
    help = 'Populates the Modulo table based on the templates in the gestion directory'

    def handle(self, *args, **options):
        self.stdout.write('Populating modules...')
        templates_dir = os.path.join(settings.BASE_DIR, 'templates', 'gestion')

        if not os.path.isdir(templates_dir):
            self.stdout.write(self.style.ERROR(f"Directory not found: {templates_dir}"))
            return

        for filename in os.listdir(templates_dir):
            if filename.endswith('_list.html'):
                model_name_lower = filename.replace('_list.html', '')
                url_name = f'{model_name_lower}_list'
                module_name = model_name_lower.replace('_', ' ').capitalize()

                try:
                    # Check if the URL name actually exists before creating the module
                    resolved_url = reverse(url_name)
                    
                    modulo, created = Modulo.objects.get_or_create(
                        nombre=module_name,
                        defaults={'url_path': resolved_url}
                    )
                    if created:
                        self.stdout.write(self.style.SUCCESS(f'Successfully created module: {module_name}'))
                    else:
                        # If it exists, update the url_path just in case it changed
                        if modulo.url_path != resolved_url:
                            modulo.url_path = resolved_url
                            modulo.save()
                            self.stdout.write(self.style.SUCCESS(f'Updated URL for module: {module_name}'))
                        else:
                             self.stdout.write(self.style.WARNING(f'Module "{module_name}" already exists.'))

                except NoReverseMatch:
                    self.stdout.write(self.style.ERROR(f'Could not find URL named "{url_name}" for template {filename}. Skipping.'))
                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'Could not process {filename}. Error: {e}'))

        self.stdout.write(self.style.SUCCESS('Finished populating modules.'))
