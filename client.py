import os
import certifi
from binance.client import Client

# Force requests to use certifi's CA bundle
os.environ['SSL_CERT_FILE'] = certifi.where()
os.environ['REQUESTS_CA_BUNDLE'] = certifi.where()
# Load API keys from environment variables (with safe defaults for testnet)
API_KEY = os.getenv("BINANCE_API_KEY","your_testnet_api_key").strip()
API_SECRET = os.getenv("BINANCE_API_SECRET","your_testnet_api_secret").strip()
def get_client():
    """Return a Binance client instance using testnet and certifi CA bundle."""
    return Client(API_KEY, API_SECRET, testnet=True)