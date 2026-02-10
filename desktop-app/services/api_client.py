import requests
import os
from supabase import create_client, Client

# Hardcoded for now, ideally in .env
SUPABASE_URL = "https://gwqugaivdumagnplpgzg.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imd3cXVnYWl2ZHVtYWducGxwZ3pnIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzA2NTQ5OTEsImV4cCI6MjA4NjIzMDk5MX0.H4uqpfk3QmhFgdI6xDsnoIgLiVtQjUV4tte2sYHxxIQ"

DJANGO_API_URL = "http://127.0.0.1:8000/api"

class ApiClient:
    def __init__(self):
        self.supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
        self.session = None
        self.user = None
        self.token = None

    def login(self, email, password):
        try:
            response = self.supabase.auth.sign_in_with_password({
                "email": email,
                "password": password
            })
            self.session = response.session
            self.user = response.user
            self.token = self.session.access_token
            return True, None
        except Exception as e:
            return False, str(e)
    
    def signup(self, email, password):
        """Register a new user"""
        try:
            response = self.supabase.auth.sign_up({
                "email": email,
                "password": password
            })
            # Auto-login after signup
            if response.user:
                self.session = response.session
                self.user = response.user
                if self.session:
                    self.token = self.session.access_token
                return True, None
            return False, "Signup failed"
        except Exception as e:
            return False, str(e)

    def get_headers(self):
        if not self.token:
            return {}
        return {"Authorization": f"Bearer {self.token}"}

    def upload_csv(self, file_path):
        if not self.token:
            raise Exception("Not authenticated")
            
        with open(file_path, "rb") as f:
            response = requests.post(
                f"{DJANGO_API_URL}/upload-csv/",
                files={"file": f},
                headers=self.get_headers()
            )
        
        if response.status_code >= 400:
             raise Exception(f"Upload failed: {response.text}")
             
        return response.json()

    def get_history(self):
        if not self.token:
             raise Exception("Not authenticated")
             
        response = requests.get(
            f"{DJANGO_API_URL}/history/",
            headers=self.get_headers()
        )
        
        if response.status_code >= 400:
             raise Exception(f"Fetch failed: {response.text}")

        return response.json()
    
    def upload_pdf(self, file_path, dataset_id):
        """Upload generated PDF to backend"""
        if not self.token:
            raise Exception("Not authenticated")
        
        with open(file_path, "rb") as f:
            response = requests.post(
                f"{DJANGO_API_URL}/upload-pdf/{dataset_id}/",
                files={"file": f},
                headers=self.get_headers()
            )
        
        if response.status_code >= 400:
            raise Exception(f"PDF upload failed: {response.text}")
        
        return response.json()

    def download_file(self, url, save_path):
        # Determine if it's a supabase URL or local API endpoint
        headers = {}
        # If it's our API endpoint (like download-pdf/ID/), we need auth headers
        if DJANGO_API_URL in url:
             headers = self.get_headers()
             
        # If it's a direct Supabase Storage URL, we likely don't need auth headers 
        # (since buckets are public) OR we might, but usually public URL is public.
        
        with requests.get(url, headers=headers, stream=True) as r:
            r.raise_for_status()
            with open(save_path, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        return save_path

# Singleton instance
api_client = ApiClient()