from normalization.models import NormalizedRecord
from properties.services import get_or_create_property


def build_properties():
    """
    Build properties from normalized records.

    Deduplication rule:
    customer + project_name + unit_number
    """

    created_count = 0

    records = NormalizedRecord.objects.filter(
        customer__isnull=False,
        property__isnull=True,
    )

    for record in records:
        # Skip rows without minimum required data
        if not record.customer or not record.project_name or not record.unit_number:
            continue

        property_obj = get_or_create_property(
            customer=record.customer,
            project_name=record.project_name,
            unit_number=record.unit_number,
            property_type=record.property_type,
        )

        if not property_obj:
            continue

        record.property = property_obj
        record.save(update_fields=["property"])
        created_count += 1

    return created_count