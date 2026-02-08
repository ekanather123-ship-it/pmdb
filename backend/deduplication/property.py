from master.models import Property, Ownership


def get_or_create_property(data):
    project = data.get("project_name")
    unit = data.get("unit_number")

    if not project or not unit:
        return None

    prop, _ = Property.objects.get_or_create(
        project_name=project,
        unit_number=unit,
        defaults={"property_type": data.get("property_type")},
    )

    return prop


def link_ownership(customer, property_obj):
    if not customer or not property_obj:
        return

    Ownership.objects.get_or_create(
        customer=customer,
        property=property_obj
    )