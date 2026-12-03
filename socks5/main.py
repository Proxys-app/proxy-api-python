import time
import requests

# Requer: pip install "requests[socks]"
# socks5h (com o 'h'): o DNS do destino e resolvido NO Proxy Movel, pela
# rede da operadora, em vez de no seu computador — mais robusto e nao
# vaza seu DNS local.

PROXY_URL = "socks5h://SEU_USUARIO:SUA_SENHA@SEU_HOST:12345"
proxies = {"http": PROXY_URL, "https": PROXY_URL}


def request_with_retry(url, tries=2):
    # O IP do Proxy Móvel roda automaticamente a cada ~5 min (até 10s de
    # interrupção durante a troca) — uma nova tentativa evita erro só por
    # causa disso.
    last_error = None
    for attempt in range(tries):
        try:
            return requests.get(url, proxies=proxies, timeout=10)
        except requests.exceptions.RequestException as e:
            last_error = e
            if attempt < tries - 1:
                time.sleep(2)
    raise last_error


response = request_with_retry("https://api.ipify.org?format=json")
print(response.json())
