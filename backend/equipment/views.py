from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.decorators import authentication_classes, permission_classes

from .analysis import analyze_chemical_equipment
from .models import Dataset
from .serializers import DatasetSerializer
from .utils import analyze_csv
from django.http import FileResponse
from .pdf_utils import generate_pdf_from_analysis
from .utils import analyze_csv
from core.authentication import SupabaseAuthentication
from core.supabase_client import get_supabase_client
from django.shortcuts import redirect
import io
from django.core.files.base import ContentFile


class UploadCSVView(APIView):
    # permission_classes = [permissions.AllowAny] # Remove AllowAny
    # authentication_classes = [] # Remove empty auth
    authentication_classes = [SupabaseAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        file = request.FILES.get("file")
        if not file:
            return Response({"error": "File required"}, status=400)
            
        result = analyze_chemical_equipment(file)
        
        # Reset file pointer to beginning before saving/uploading
        file.seek(0)
        
        csv_url = None
        supabase = get_supabase_client()
        
        if supabase:
            try:
                # Read file content safely
                file_content = file.read()
                file_path = f"{request.user.username}/{file.name}" # Organize by user
                
                # Upload to Supabase 'uploads' bucket
                print(f"Attempting to upload to 'uploads' bucket: {file_path}")
                res = supabase.storage.from_("uploads").upload(
                    file_path, 
                    file_content, 
                    {"content-type": "text/csv", "upsert": "true"}
                )
                print(f"Supabase Upload Response: {res}")
                
                # Get Public URL
                csv_url = supabase.storage.from_("uploads").get_public_url(file_path)
                print(f"Supabase Public URL: {csv_url}")
                
                # Reset file pointer again
                file.seek(0)
            except Exception as e:
                print(f"❌ Supabase Upload Error: {e}")
                # Important: If upload fails, we might still want to save locally?
                # But for now, we just log it. The csv_url will be None.
        
        # Save to database
        dataset = Dataset.objects.create(
            user_id=request.user.username, # Supabase ID
            file_name=file.name,
            csv_file=file, 
            csv_url=csv_url,
            summary=result,
            row_count=result.get("file_info", {}).get("total_rows", 0),
            column_count=result.get("file_info", {}).get("total_columns", 0)
        )
        
        # We now expect the frontend to generate and upload the PDF
        result["dataset_id"] = dataset.id
        
        return Response(result)
        
        
class GeneratePDFView(APIView):
    permission_classes = [permissions.AllowAny]
    authentication_classes = []
    
    # This view is legacy/standalone and might break with new pdf_utils
    # But sticking to current scope, we focus on DownloadPDFView
    def post(self, request):
        return Response({"error": "Use upload-csv to generate reports"}, status=400)

class DatasetHistoryView(APIView):
    authentication_classes = [SupabaseAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        datasets = Dataset.objects.filter(user_id=request.user.username).order_by("-uploaded_at")[:5]
        serializer = DatasetSerializer(datasets, many=True)
        return Response(serializer.data)


class DownloadCSVView(APIView):
    authentication_classes = [SupabaseAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, dataset_id):
        try:
            dataset = Dataset.objects.get(id=dataset_id, user_id=request.user.username)
        except Dataset.DoesNotExist:
            return Response({"error": "Dataset not found"}, status=404)

        if dataset.csv_url:
             return redirect(dataset.csv_url)

        if not dataset.csv_file:
             return Response({"error": "File not found"}, status=404)

        return FileResponse(
            dataset.csv_file,
            as_attachment=True,
            filename=dataset.file_name
        )


class DownloadPDFView(APIView):
    authentication_classes = [SupabaseAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, dataset_id):
        try:
            dataset = Dataset.objects.get(id=dataset_id, user_id=request.user.username)
        except Dataset.DoesNotExist:
            return Response({"error": "Dataset not found"}, status=404)

        # 1. Prefer Supabase URL if available
        if dataset.pdf_url:
             return redirect(dataset.pdf_url)

        # 2. Check local file, if missing try to generate it
        if not dataset.pdf_report:
            print(f"📄 PDF not found for dataset {dataset_id}, generating on fly...")
            try:
                # Generate PDF from stored summary
                pdf_buffer = generate_pdf_from_analysis(dataset.summary)
                
                if pdf_buffer:
                    # Save to dataset for future use
                    filename = f"{dataset.file_name}_report.pdf"
                    dataset.pdf_report.save(filename, ContentFile(pdf_buffer.getvalue()))
                    dataset.save()
                    
                    # Reset buffer for response
                    pdf_buffer.seek(0)
                    return FileResponse(
                        pdf_buffer,
                        as_attachment=True,
                        filename=filename
                    )
            except Exception as e:
                print(f"❌ Failed to generate PDF: {e}")
                return Response({"error": f"Failed to generate report: {str(e)}"}, status=500)

        if not dataset.pdf_report:
             return Response({"error": "Report could not be generated"}, status=404)

        return FileResponse(
            dataset.pdf_report,
            as_attachment=True,
            filename=f"{dataset.file_name}_report.pdf"
        )





class UploadPDFView(APIView):
    authentication_classes = [SupabaseAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, dataset_id):
        file = request.FILES.get("file")
        if not file:
            return Response({"error": "File required"}, status=400)

        try:
            dataset = Dataset.objects.get(id=dataset_id, user_id=request.user.username)
        except Dataset.DoesNotExist:
            return Response({"error": "Dataset not found"}, status=404)

        pdf_url = None
        supabase = get_supabase_client()
        
        if supabase:
            try:
                # Read content safely
                file_content = file.read()
                file.seek(0) # Reset before saving locally
                
                # Upload to Supabase 'reports' bucket
                file_path = f"{request.user.username}/{dataset.file_name}_report.pdf" # Organize by user
                print(f"Attempting to upload PDF to 'reports' bucket: {file_path}")
                res = supabase.storage.from_("reports").upload(
                    file_path, 
                    file_content, 
                    {"content-type": "application/pdf", "upsert": "true"}
                )
                print(f"Supabase PDF Upload Response: {res}")
                
                # Get Public URL
                pdf_url = supabase.storage.from_("reports").get_public_url(file_path)
                print(f"Supabase PDF Public URL: {pdf_url}")
                
            except Exception as e:
                print(f"❌ Supabase PDF Upload Error: {e}")

        # Update dataset with URL and file (local backup)
        dataset.pdf_url = pdf_url
        dataset.pdf_report.save(f"{dataset.file_name}_report.pdf", file)
        dataset.save()

        # Verify saved file is non-empty
        try:
            saved_size = getattr(dataset.pdf_report, 'size', None)
            if not saved_size or saved_size == 0:
                print(f"⚠️ PDF uploaded but saved file size is zero for dataset {dataset_id}")
                return Response({"error": "PDF upload resulted in empty file"}, status=500)
        except Exception as e:
            print(f"Error verifying saved PDF: {e}")

        return Response({"message": "PDF uploaded successfully"})