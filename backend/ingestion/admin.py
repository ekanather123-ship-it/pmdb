from django.contrib import admin
from .models import SourceFile, StagingRecord, ColumnMapping
from .services import ingest_excel
from normalization.services import normalize_source_file


@admin.register(SourceFile)
class SourceFileAdmin(admin.ModelAdmin):
    list_display = ("id", "file", "uploaded_at", "status")
    list_filter = ("status",)
    search_fields = ("file",)
    actions = ["run_ingestion", "run_normalization"]

    def run_ingestion(self, request, queryset):
        for source_file in queryset:
            ingest_excel(source_file.id)
        self.message_user(request, "Ingestion started successfully")

    run_ingestion.short_description = "Run ingestion (create staging records)"
    
    def run_normalization(modeladmin, request, queryset):
        for source_file in queryset:
            count = normalize_source_file(source_file.id)
            modeladmin.message_user(
                request,
                f"Normalized {count} records for {source_file.file.name}"
            )
    run_normalization.short_description = "Run normalization (create normalized records)"

@admin.register(StagingRecord)
class StagingRecordAdmin(admin.ModelAdmin):
    list_display = ("id", "source_file", "row_number")
    list_filter = ("source_file",)


@admin.register(ColumnMapping)
class ColumnMappingAdmin(admin.ModelAdmin):
    list_display = ("source_column", "target_field", "created_at")
    list_filter = ("target_field",)
    search_fields = ("source_column",)