from properties.models import Property
from customers.models import Customer


def get_or_create_property(
    *,
    customer: Customer,
    project_name: str | None,
    unit_number: str | None,
    property_type: str | None,
):
    """
    Deduplication rule:
    Same customer + same project_name + same unit_number = same property
    """

    # Normalize empty strings to None
    project_name = project_name.strip() if project_name else None
    unit_number = unit_number.strip() if unit_number else None
    property_type = property_type or None

    # If minimum required fields are missing, skip
    if not customer or not project_name or not unit_number:
        return None

    property_obj, created = Property.objects.get_or_create(
        customer=customer,
        project_name=project_name,
        unit_number=unit_number,
        defaults={
            "property_type": property_type,
        },
    )

    return property_obj

from normalization.models import NormalizedRecord

def property_data_quality_report():
    return {
        "total_normalized": NormalizedRecord.objects.count(),
        "linked_properties": NormalizedRecord.objects.filter(property__isnull=False).count(),
        "missing_customer": NormalizedRecord.objects.filter(customer__isnull=True).count(),
        "missing_project": NormalizedRecord.objects.filter(project_name__isnull=True).count(),
        "missing_unit": NormalizedRecord.objects.filter(unit_number__isnull=True).count(),
    }