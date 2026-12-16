from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand

from catalog.indexing import index_text_item
from catalog.models import MediaItem


class Command(BaseCommand):
    help = "Load and index the R1 sample text documents"

    def handle(self, *args, **options):
        folder = Path(settings.BASE_DIR) / "sample_data" / "r1_documents"

        for path in sorted(folder.glob("*.txt")):
            first_line = path.read_text(encoding="utf-8").splitlines()[0]
            title = first_line.removeprefix("MapleStone Bank - ").strip()

            item, created = MediaItem.objects.get_or_create(
                title=title,
                defaults={"media_type": MediaItem.MediaType.TEXT, "category": "Sample"},
            )
            if created:
                with path.open("rb") as f:
                    item.file.save(path.name, File(f), save=True)

            n = index_text_item(item)
            label = "NEW" if created else "OLD"
            self.stdout.write(f"{label}  {title}: {n} chunk(s)")

        self.stdout.write(self.style.SUCCESS("All sample documents indexed."))