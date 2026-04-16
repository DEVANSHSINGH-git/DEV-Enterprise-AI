"""
DEV — HTTP Client Factory
Provides SSL-aware httpx clients for corporate/college networks.
"""
import ssl
import httpx
from config.settings import APP_ENV


def get_http_client(**kwargs) -> httpx.Client:
    """
    Get an httpx Client configured for the current environment.
    In development, handles SSL certificate issues from corporate proxies.
    """
    defaults = {"timeout": 30.0}
    defaults.update(kwargs)

    if APP_ENV == "development":
        # Corporate/college networks may intercept SSL with custom CAs
        defaults.setdefault("verify", False)

    return httpx.Client(**defaults)


def http_get(url: str, **kwargs) -> httpx.Response:
    """Make a GET request with SSL handling."""
    with get_http_client() as client:
        return client.get(url, **kwargs)


def http_post(url: str, **kwargs) -> httpx.Response:
    """Make a POST request with SSL handling."""
    with get_http_client() as client:
        return client.post(url, **kwargs)
