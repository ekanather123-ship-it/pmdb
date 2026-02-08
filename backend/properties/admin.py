from django.contrib import admin
from .models import Property
import csv
from django.http import HttpResponse
from datetime import date

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "project_name",
        "unit_number",
        "property_type",
        "registration_date",
        "created_at",
    )
    search_fields = (
        "project_name",
        "unit_number",
        "customer__name",
    )
    list_filter = ("property_type",)

    @admin.action(description="Export Property Master (CSV)")
    def export_property_master(modeladmin, request, queryset):
        today = date.today().strftime("%Y%m%d")
        filename = f"property_master_{today}.csv"

        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = f'attachment; filename="{filename}"'

        writer = csv.writer(response)

        # CSV header
        writer.writerow([
            "Property ID",
            "Customer ID",
            "Customer Name",
            "Project Name",
            "Unit Number",
            "Property Type",
            "Registration Date",
        ])

        for prop in queryset.select_related("customer").order_by("id"):
            writer.writerow([
                prop.id,
                prop.customer.id if prop.customer else "",
                prop.customer.name if prop.customer else "",
                prop.project_name,
                prop.unit_number,
                prop.property_type,
                prop.registration_date,
            ])

        return response
    actions = [export_property_master]