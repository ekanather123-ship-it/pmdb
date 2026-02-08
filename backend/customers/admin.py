from datetime import date
from django.contrib import admin
from customers.models import Customer
from django.http import HttpResponse
import csv
from customers.processor import build_customers



@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "phone", "email","nationality", "created_at")
    search_fields = ("name", "phone", "email")

    @admin.action(description="Export Customer Master (CSV)")
    def export_customer_master(modeladmin, request, queryset):
        today = date.today().strftime("%Y%m%d")
        filename = f"customers_master_{today}.csv"

        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = f'attachment; filename="{filename}"'

        writer = csv.writer(response)

        # CSV header
        writer.writerow([
            "Customer ID",
            "Name",
            "Phone",
            "Email",
            "Nationality",
        ])

        # Rows
        for customer in queryset.order_by("id"):
            writer.writerow([
                customer.id,
                customer.name,
                customer.phone,
                customer.email,
                customer.nationality,
            ])

        return response


    @admin.action(description="Build customers from normalized records")
    def build_customers_action(self, request, queryset):
            count = build_customers()
            self.message_user(
                request,
                f"{count} customers assigned to normalized records"
            )

    actions = [build_customers_action, export_customer_master]