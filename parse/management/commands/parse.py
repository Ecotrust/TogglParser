from django.core.management.base import BaseCommand

from parse.converter import add_arguments, convert


class Command(BaseCommand):
    help = 'parses input .CSV for Dynamics Import (Luna)'

    def add_arguments(self, parser):
        add_arguments(parser)

    def handle(self, *args, **options):
        convert(options['in_csv'], options['out_csv'])
