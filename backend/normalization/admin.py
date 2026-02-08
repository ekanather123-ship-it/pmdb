from datetime import date
from django.contrib import admin
from django.http import HttpResponse
import csv
from normalization.models import NormalizedRecord


@admin.register(NormalizedRecord)
class NormalizedRecordAdmin(admin.ModelAdmin):
    
    list_display = (
        "id",
        "customer",
        "project_name",
        "unit_number",
        "is_valid",
        "validation_errors",
    )

    list_filter = (
        "is_valid",
    )

    search_fields = (
        "project_name",
        "unit_number",
        "customer__name",
    )
    @admin.action(description="Export Duplicate / Validation Report (CSV)")
    def export_duplicate_report(modeladmin, request, queryset):
        today = date.today().strftime("%Y%m%d")
        filename = f"duplicate_report_{today}.csv"

        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = f'attachment; filename="{filename}"'

        writer = csv.writer(response)

        # CSV header
        writer.writerow([
            "Normalized Record ID",
            "Customer ID",
            "Customer Name",
            "Project Name",
            "Unit Number",
            "Property ID",
            "Is Valid",
            "Validation Errors",
        ])

        for record in queryset.select_related("customer", "property").order_by("id"):
            writer.writerow([
                record.id,
                record.customer.id if record.customer else "",
                record.customer.name if record.customer else "",
                record.project_name,
                record.unit_number,
                record.property.id if record.property else "",
                record.is_valid,
                record.validation_errors,
            ])

        return response
    actions = [export_duplicate_report]