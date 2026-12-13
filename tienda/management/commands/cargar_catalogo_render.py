
from pathlib import Path

from django.conf import settings
from django.core.management import BaseCommand, CommandError, call_command

from tienda.models import Categoria, Juego


class Command(BaseCommand):
    help = "Carga el catálogo inicial en la base de datos de producción."

    def handle(self, *args, **options):
        archivo = Path(settings.BASE_DIR) / "datos_catalogo.json"

        if not archivo.exists():
            raise CommandError("No se encontró datos_catalogo.json.")

        if Juego.objects.exists():
            self.stdout.write(
                self.style.WARNING(
                    "El catálogo ya contiene juegos. Se omite la importación."
                )
            )
            return

        if Categoria.objects.exists():
            raise CommandError(
                "Hay categorías, pero no juegos. Revisa la base de datos antes de importar."
            )

        call_command("loaddata", str(archivo))

        self.stdout.write(
            self.style.SUCCESS("Catálogo cargado correctamente.")
        )
