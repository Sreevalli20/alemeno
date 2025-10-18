from celery import shared_task
import pandas as pd
from .models import Customer, Loan
from django.utils.dateparse import parse_date
@shared_task
def ingest_excel(customer_path, loan_path):
    dfc = pd.read_excel(customer_path)
    dfl = pd.read_excel(loan_path)
    for _, row in dfc.iterrows():
        Customer.objects.update_or_create(
            customer_id = int(row.get('customer_id',0)) or None,
            defaults = {
                'first_name': row.get('first_name',''),
                'last_name': row.get('last_name',''),
                'monthly_income': float(row.get('monthly_salary') or row.get('monthly_income') or 0),
                'phone_number': str(row.get('phone_number','')),
                'approved_limit': float(row.get('approved_limit') or 0),
                'current_debt': float(row.get('current_debt') or 0),
            }
        )
    for _, row in dfl.iterrows():
        cid = int(row.get('customer_id',0))
        try:
            cust = Customer.objects.get(customer_id=cid)
        except Customer.DoesNotExist:
            continue
        Loan.objects.update_or_create(
            loan_id = int(row.get('loan_id',0)) or None,
            defaults = {
                'customer': cust,
                'loan_amount': float(row.get('loan_amount') or 0),
                'tenure': int(row.get('tenure') or 0),
                'interest_rate': float(row.get('interest_rate') or 0),
                'monthly_repayment': float(row.get('monthly_repayment') or 0),
                'emis_paid_on_time': int(row.get('EMIs_paid_on_time') or 0),
                'start_date': parse_date(str(row.get('start_date'))) if row.get('start_date') else None,
                'end_date': parse_date(str(row.get('end_date'))) if row.get('end_date') else None,
            }
        )
    return True
