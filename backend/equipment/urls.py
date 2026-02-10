from django.urls import path
from .views import UploadCSVView, DatasetHistoryView, GeneratePDFView, DownloadCSVView, DownloadPDFView, UploadPDFView

urlpatterns = [
    path("upload-csv/", UploadCSVView.as_view(), name="upload-csv"),
    path("history/", DatasetHistoryView.as_view(), name="dataset-history"),
    path("download-csv/<int:dataset_id>/", DownloadCSVView.as_view(), name="download-csv"),
    path("download-pdf/<int:dataset_id>/", DownloadPDFView.as_view(), name="download-pdf"),
    path("upload-pdf/<int:dataset_id>/", UploadPDFView.as_view(), name="upload-pdf"),
    path("generate-pdf/", GeneratePDFView.as_view(), name="generate-pdf"),
]