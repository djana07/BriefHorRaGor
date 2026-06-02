from supabase import create_client

url = "SUPABASE_URL"
key = "SUPABASE_KEY"

supabase = create_client(url, key)

def push_data(movie):
    supabase.table("horror_movies").insert(movie).execute()