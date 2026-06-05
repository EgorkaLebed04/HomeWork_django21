import csv

from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        with open('phones.csv', 'r') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for phone in phones:
            # TODO: Добавьте сохранение модели
            phone.popitem()
            phone.pop('id')
            phone_item = (list(phone.values()))
            obj = Phone(name = phone_item[0], image = phone_item[1], price = int(phone_item[2]), release_date = phone_item[3], lte_exists = phone_item[-1])
            obj.save()

