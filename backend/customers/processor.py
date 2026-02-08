from normalization.models import NormalizedRecord
from customers.services import get_or_create_customer

def build_customers():
    count = 0
    records = NormalizedRecord.objects.filter(customer__isnull=True)

    for record in records:
        customer = get_or_create_customer(
            record.owner_name,
            record.phone,
            record.email
        )
        record.customer = customer
        record.save(update_fields=["customer"])
        count += 1

    return count