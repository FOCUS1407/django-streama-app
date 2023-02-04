from django.core.management.base import BaseCommand
import os

class Command(BaseCommand):
    help = "update with remote branch."

    def add_arguments(self, parser):
        parser.add_argument('sample', nargs='+')

    def handle(self, *args, **options):
        raise NotImplementedError()
