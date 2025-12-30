import requests
import time
import pandas as pd
from config import SNOV_CLIENT_ID, SNOV_CLIENT_SECRET

SNOV_AUTH_URL = "https://api.snov.io/v1/oauth/access_token"
DOMAIN_SEARCH_URL = "https://api.snov.io/v2/domain-emails-with-info"

_access_token = None
_token_expiry = 0

def get_snov_access_token():
    """
    Fetch and cache Snov.io OAuth access token (valid for 1 hour)
    """
    global _access_token, _token_expiry

    if _access_token and time.time() < _token_expiry:
        return _access_token

    payload = {
        "grant_type": "client_credentials",
        "client_id": SNOV_CLIENT_ID,
        "client_secret": SNOV_CLIENT_SECRET,
    }

    response = requests.post(SNOV_AUTH_URL, data=payload)
    response.raise_for_status()

    data = response.json()

    _access_token = data["access_token"]
    _token_expiry = time.time() + data["expires_in"] - 60  # buffer

    return _access_token


def fetch_leads_from_domain(domain, limit=5):
    token = get_snov_access_token()

    params = {
        "access_token": token,
        "domain": domain,
        "limit": limit,
    }

    response = requests.get(
        "	https://api.snov.io/v2/emails-by-domain-by-name/start",
        params=params
    )

    if response.status_code != 200:
        return pd.DataFrame()

    emails = response.json().get("emails", [])
    if not emails:
        return pd.DataFrame()

    leads = []
    for e in emails:
        leads.append({
            "Name": f"{e.get('firstName', '')} {e.get('lastName', '')}".strip() or "Lead",
            "Email": e.get("email"),
            "Company": domain,
            "Role": e.get("position") or "Unknown",
        })

    return pd.DataFrame(leads)
