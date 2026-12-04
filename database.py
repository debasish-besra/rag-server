import os
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()  # Load environment variables from .env file

# Supabase credentials from environment variables
supabase_url = os.getenv("SUPABASE_API_URL")
supabase_key = os.getenv("SUPABASE_SECRET_KEY")

if not supabase_url or not supabase_key:
    raise ValueError("Missing Supabase credentials in environment variables")

# Create Supabase client
supabase: Client = create_client(supabase_url, supabase_key)