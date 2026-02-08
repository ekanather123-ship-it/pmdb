from django.db import models

class SourceFile(models.Model):
    STATUS_CHOICES = (
        ("uploaded", "Uploaded"),
        ("processed", "Processed"),
        ("failed", "Failed"),
    )

    file = models.FileField(upload_to="source_files/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="uploaded"
    )

    def __str__(self):
        return self.file.name


class StagingRecord(models.Model):
    source_file = models.ForeignKey(SourceFile, on_delete=models.CASCADE)
    sheet_name = models.CharField(max_length=100) 
    row_number = models.IntegerField()
    raw_data = models.JSONField()

    def __str__(self):
        return f"{self.source_file.file.name} - Row {self.row_number}"
    
class ColumnMapping(models.Model):
    """
    Stores mapping between source Excel column and canonical field
    """
    source_column = models.CharField(max_length=255)
    target_field = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("source_column", "target_field")

    def __str__(self):
        return f"{self.source_column} → {self.target_field}"