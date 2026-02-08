from django.db import models
from ingestion.models import StagingRecord
from customers.models import Customer

class NormalizedRecord(models.Model):
    staging_record = models.OneToOneField(
        StagingRecord,
        on_delete=models.CASCADE,
        related_name="normalized"
    )

    # Core customer fields
    owner_name = models.CharField(max_length=255, null=True, blank=True)
    phone = models.CharField(max_length=50, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
     

    # Property fields
    project_name = models.CharField(max_length=255, null=True, blank=True)
    unit_number = models.CharField(max_length=100, null=True, blank=True)
    property_type = models.CharField(max_length=100, null=True, blank=True)

    customer = models.ForeignKey(
                    Customer,
                    null=True,
                    blank=True,
                    on_delete=models.SET_NULL,
                    related_name="normalized_records"
                )
    #  PROPERTY LINK 
    property = models.ForeignKey(
                    "properties.Property",
                    null=True,
                    blank=True,
                    on_delete=models.SET_NULL,
                    related_name="normalized_records"
                )
                            
    is_valid = models.BooleanField(default=True)
    validation_errors = models.TextField(null=True, blank=True)
    
    normalized_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Normalized Row {self.staging_record.row_number}"
    
    # Additional normalized fields can be added here as needed

