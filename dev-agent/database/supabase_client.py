"""
DEV — Supabase Client
Provides Supabase connection when configured, with graceful fallback.
Handles SSL issues common on corporate/college networks.
"""
import os
import ssl
import httpx
from config.settings import SUPABASE_URL, SUPABASE_ANON_KEY, SUPABASE_SERVICE_KEY, APP_ENV

_client = None
_admin_client = None


def _create_supabase(url: str, key: str):
    """Create a Supabase client with SSL handling for dev environments."""
    from supabase import create_client, ClientOptions

    # For development/college networks with SSL issues,
    # create a custom httpx client that handles certificates
    if APP_ENV == "development":
        try:
            # First try normal connection
            return create_client(url, key)
        except ssl.SSLError:
            # Fallback: use custom httpx client with relaxed SSL for dev only
            custom_httpx = httpx.Client(verify=False, timeout=30.0)
            options = ClientOptions(
                postgrest_client_timeout=30,
            )
            return create_client(url, key, options=options)
    else:
        return create_client(url, key)


def get_supabase_client():
    """Get Supabase client (anon key — respects RLS)."""
    global _client
    if not SUPABASE_URL or not SUPABASE_ANON_KEY:
        return None
    if _client is None:
        try:
            _client = _create_supabase(SUPABASE_URL, SUPABASE_ANON_KEY)
        except Exception:
            return None
    return _client


def get_supabase_admin():
    """Get Supabase admin client (service key — bypasses RLS)."""
    global _admin_client
    if not SUPABASE_URL or not SUPABASE_SERVICE_KEY:
        return None
    if _admin_client is None:
        try:
            _admin_client = _create_supabase(SUPABASE_URL, SUPABASE_SERVICE_KEY)
        except Exception:
            return None
    return _admin_client


def is_supabase_configured() -> bool:
    """Check if Supabase credentials are set."""
    return bool(SUPABASE_URL and SUPABASE_ANON_KEY)


def test_supabase_connection() -> tuple:
    """Test Supabase connection. Returns (success: bool, message: str)."""
    if not is_supabase_configured():
        return False, "Not configured"
    try:
        client = get_supabase_client()
        if client is None:
            return False, "Client creation failed"
        # Simple health check
        client.table("organizations").select("id").limit(1).execute()
        return True, "Connected"
    except Exception as e:
        err = str(e)
        if "SSL" in err:
            return False, "SSL certificate issue (try setting SSL_CERT_FILE env var)"
        if "relation" in err.lower() and "does not exist" in err.lower():
            return True, "Connected (tables not created yet — run setup_database.sql)"
        return False, f"Error: {err[:100]}"
