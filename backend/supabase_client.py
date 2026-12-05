from supabase import create_client
from config import SUPABASE_URL, SUPABASE_ANON_KEY, SUPABASE_SERVICE_KEY

# Public client (respects security rules)
supabase = create_client(SUPABASE_URL, SUPABASE_ANON_KEY)

# Admin client (bypasses security rules - use carefully!)
supabase_admin = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)
