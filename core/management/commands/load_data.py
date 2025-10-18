from django.core.management.base import BaseCommand
from core.tasks import ingest_excel
class Command(BaseCommand):
    help = 'Load customer_data.xlsx and loan_data.xlsx into DB (uses celery task)'
    def add_arguments(self, parser):
        parser.add_argument('--sync', action='store_true', help='Run ingestion synchronously')
    def handle(self, *args, **options):
        import os
        BASE = os.path.join(os.getcwd(), 'data')
        customer_path = os.path.join(BASE, 'customer_data.xlsx')
        loan_path = os.path.join(BASE, 'loan_data.xlsx')
        if options['sync']:
            ingest_excel(customer_path, loan_path)
            self.stdout.write(self.style.SUCCESS('Ingestion completed (sync).'))
        else:
            ingest_excel.delay(customer_path, loan_path)
            self.stdout.write(self.style.SUCCESS('Ingestion task queued.'))
