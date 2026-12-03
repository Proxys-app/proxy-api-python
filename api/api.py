import requests

BASE = "https://proxys.app/api/public"
API_TOKEN = "SEU_TOKEN_DE_API"          # Meu painel -> APIs
ROTATE_TOKEN = "SEU_TOKEN_DE_ROTACAO"   # Meu painel -> APIs

print(requests.get(f"{BASE}/proxy-status/{API_TOKEN}", timeout=15).json())
print(requests.get(f"{BASE}/rotate/{ROTATE_TOKEN}", timeout=30).json())
print(requests.get(f"{BASE}/current-ip/{API_TOKEN}", timeout=30).json())
