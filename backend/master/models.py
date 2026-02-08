from django.db import models


class Customer(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=50, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)

    def __str__(self):
        return self.name


class Property(models.Model):
    project_name = models.CharField(max_length=255)
    unit_number = models.CharField(max_length=100)
    property_type = models.CharField(max_length=100, null=True, blank=True)


class Ownership(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    property = models.ForeignKey(Property, on_delete=models.CASCADE)