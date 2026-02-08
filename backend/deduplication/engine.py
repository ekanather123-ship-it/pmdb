from normalization.models import NormalizedRecord
from deduplication.customer import get_or_create_customer
from deduplication.property import get_or_create_property, link_ownership


def build_master_data(source_file):
    records = NormalizedRecord.objects.filter(
        source_record__staging_record__source_file=source_file
    )

    created = 0

    for record in records:
        data = {
            "owner_name": record.owner_name,
            "phone": record.phone,
            "email": record.email,
            "project_name": record.project_name,
            "unit_number": record.unit_number,
            "property_type": record.property_type,
        }

        customer, _ = get_or_create_customer(data)
        property_obj = get_or_create_property(data)

        if customer and property_obj:
            link_ownership(customer, property_obj)
            created += 1

    return created