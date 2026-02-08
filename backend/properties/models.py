from django.db import models
from customers.models import Customer
from normalization.models import NormalizedRecord


class Property(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="properties",
        null=True,
        blank=True
    )

    project_name = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )

    unit_number = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    property_type = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )
    
    registration_date = models.DateField(
        null=True,
        blank=True
    )


    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = (
            "customer",
            "project_name",
            "unit_number",
        )

    def __str__(self):
        return f"{self.customer.name} | {self.project_name} | {self.unit_number}"