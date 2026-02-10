from django.db import models

class Dataset(models.Model):
    user_id = models.CharField(max_length=255, db_index=True, null=True, blank=True)
    file_name = models.CharField(max_length=255)
    csv_file = models.FileField(upload_to='uploads/', null=True, blank=True)
    pdf_report = models.FileField(upload_to='reports/', null=True, blank=True)
    
    # New fields for Supabase Storage URLs
    csv_url = models.CharField(max_length=500, null=True, blank=True)
    pdf_url = models.CharField(max_length=500, null=True, blank=True)
    
    uploaded_at = models.DateTimeField(auto_now_add=True)

    row_count = models.IntegerField()
    column_count = models.IntegerField()

    summary = models.JSONField()  # 👈 key part

    def __str__(self):
        return f"{self.file_name} ({self.user_id})"