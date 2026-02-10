import requests
from rest_framework import authentication
from rest_framework import exceptions
from django.conf import settings
from django.contrib.auth.models import User

class SupabaseAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.headers.get("Authorization")
        
        if not auth_header or not auth_header.startswith("Bearer "):
            return None  # Let other auth classes handle it or fail permissions
            
        token = auth_header.split(" ")[1]
        
        # Verify token with Supabase
        # We use the User endpoint which requires a valid JWT
        supabase_url = "https://gwqugaivdumagnplpgzg.supabase.co" # Hardcoded for now based on frontend .env
        user_url = f"{supabase_url}/auth/v1/user"
        
        try:
            response = requests.get(
                user_url, 
                headers={
                    "Authorization": f"Bearer {token}",
                    "apikey": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imd3cXVnYWl2ZHVtYWducGxwZ3pnIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzA2NTQ5OTEsImV4cCI6MjA4NjIzMDk5MX0.H4uqpfk3QmhFgdI6xDsnoIgLiVtQjUV4tte2sYHxxIQ" # Hardcoded anon key
                }
            )
            
            if response.status_code != 200:
                print(f"Supabase Auth Error: {response.status_code} - {response.text}")
                raise exceptions.AuthenticationFailed("Invalid token")
                
            user_data = response.json()
            user_id = user_data.get("id")
            email = user_data.get("email")
            
            # Create a temporary user object
            user = User(username=user_id, email=email)
            return (user, None)
            
        except requests.exceptions.RequestException as e:
            print(f"Supabase Request Error: {e}")
            raise exceptions.AuthenticationFailed("Failed to verify token")
