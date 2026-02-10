from django.contrib import admin
from .models import Dataset


@admin.register(Dataset)
class DatasetAdmin(admin.ModelAdmin):
    list_display = (
        "file_name",
        "uploaded_at",
        "row_count",
        "column_count",
    )

    list_filter = ("uploaded_at",)
    search_fields = ("file_name",)
    readonly_fields = ("uploaded_at",)

    def has_add_permission(self, request):
        # prevent manual admin inserts (CSV only)
        return False