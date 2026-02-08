from master.models import Customer


def get_or_create_customer(data):
    name = data.get("owner_name")

    if not name:
        return None, False

    customer, created = Customer.objects.get_or_create(
        name=name,
        defaults={
            "phone": data.get("phone"),
            "email": data.get("email"),
        }
    )

    return customer, created