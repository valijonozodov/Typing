from django.core.management.base import BaseCommand
from django.db import transaction
from accounts.models import Profile


class Command(BaseCommand):
    help = "Reset all ELO ratings to default value"

    def add_arguments(self, parser):
        parser.add_argument(
            "--value", type=int, default=200, help="ELO value to reset to (default: 200)"
        )
        parser.add_argument(
            "--dry-run", action="store_true", help="Show how many profiles would be updated without making changes"
        )

    def handle(self, *args, **options):
        value = options["value"]
        dry_run = options["dry_run"]
        count = Profile.objects.count()

        if dry_run:
            self.stdout.write(self.style.WARNING(f"DRY RUN: {count} profiles would be updated to ELO {value}"))
            return

        with transaction.atomic():
            Profile.objects.all().update(elo=value)

        self.stdout.write(self.style.SUCCESS(f"✓ {count} ta profil ELO {value} ga reset qilindi"))