import os
from supabase import create_client, Client

# Ideally these should be in settings.py or .env
# For now, using hardcoded values based on previous context or placeholders
# User said "buckets are created", so we just need valid credentials.
# Using the URL/Key from authentication.py as a fallback

SUPABASE_URL = os.environ.get("SUPABASE_URL", "https://gwqugaivdumagnplpgzg.supabase.co")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imd3cXVnYWl2ZHVtYWducGxwZ3pnIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NzA2NTQ5OTEsImV4cCI6MjA4NjIzMDk5MX0.H4uqpfk3QmhFgdI6xDsnoIgLiVtQjUV4tte2sYHxxIQ")

def get_supabase_client() -> Client:
    try:
        url: str = SUPABASE_URL
        key: str = SUPABASE_KEY
        return create_client(url, key)
    except Exception as e:
        print(f"Error initializing Supabase client: {e}")
        return None
