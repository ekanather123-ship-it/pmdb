from django.shortcuts import render, get_object_or_404
from customers.models import Customer
from properties.models import Property


def customer_profile(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)

    properties = Property.objects.filter(
        customer=customer
    ).order_by("project_name", "unit_number")

    return render(
        request,
        "customers/profile.html",
        {
            "customer": customer,
            "properties": properties,
        }
    )