from customers.models import Customer

def get_or_create_customer(owner_name, phone, email):
    customer = None

    if phone:
        customer = Customer.objects.filter(phone=phone).first()

    if not customer and email:
        customer = Customer.objects.filter(email=email).first()

    if customer:
        return customer

    return Customer.objects.create(
        name=owner_name,
        phone=phone,
        email=email
    )