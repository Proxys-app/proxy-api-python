[![proxys.app: Proxy Móvel brasileiro dedicado](assets/banner.png)](https://proxys.app)

# API Proxy Python: Proxy Móvel brasileiro (proxys.app)

[English](README.en.md)

Exemplos em Python para usar o [Proxy Móvel brasileiro da proxys.app](https://proxys.app): conexão por HTTP e por SOCKS5, com nova tentativa durante a troca automática de IP, e chamadas da API para trocar o IP e consultar o estado da proxy.

Cada Proxy Móvel é dedicado (o IP não é dividido com outro cliente) e sai por IP de operadora móvel brasileira real.

## Planos

| Plano | Preço | Banda |
|---|---|---|
| Diário | R$ 24,99 | Ilimitada |
| Semanal | R$ 119,99 | Ilimitada |
| Mensal | R$ 349,99 | Ilimitada, com troca de IP sob demanda |
| Por GB | a partir de R$ 4,99 | Limitada ao total de GB contratado |

Pix ou cartão, liberação em minutos. Preços de dezembro de 2026; os atuais estão sempre em [proxys.app/planos](https://proxys.app/planos).

## Conectar pelo proxy

Troque `SEU_HOST`, `12345`, `SEU_USUARIO` e `SUA_SENHA` pelos dados de **Meu painel → Como usar**. Com o Proxy Móvel ativo, o painel mostra esses mesmos exemplos já preenchidos.

**HTTP** ([http/main.py](http/main.py))

```python
import time
import requests


PROXY_URL = "http://SEU_USUARIO:SUA_SENHA@SEU_HOST:12345"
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
```

**SOCKS5** ([socks5/main.py](socks5/main.py))

```python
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
```

Para rodar:

```sh
pip install "requests[socks]"
python main.py
```

## API: trocar o IP e consultar o estado

Não precisa de login: o token na URL é a credencial (trate como senha). Os tokens ficam em **Meu painel → APIs**.

| Ação | Endpoint | Limite |
|---|---|---|
| Trocar o IP | `GET /api/public/rotate/{token_de_rotacao}` | 1 por minuto por proxy |
| IP atual | `GET /api/public/current-ip/{token_de_api}` | 1 a cada 3 s |
| Estado da proxy | `GET /api/public/proxy-status/{token_de_api}` | 10 a cada 10 s |

[api/api.py](api/api.py):

```python
import requests

BASE = "https://proxys.app/api/public"
API_TOKEN = "SEU_TOKEN_DE_API"          # Meu painel -> APIs
ROTATE_TOKEN = "SEU_TOKEN_DE_ROTACAO"   # Meu painel -> APIs

print(requests.get(f"{BASE}/proxy-status/{API_TOKEN}", timeout=15).json())
print(requests.get(f"{BASE}/rotate/{ROTATE_TOKEN}", timeout=30).json())
print(requests.get(f"{BASE}/current-ip/{API_TOKEN}", timeout=30).json())
```

Respostas e erros detalhados: [proxys.app/integracao](https://proxys.app/integracao).

## Outros repositórios

- **Linguagens:** [Python](https://github.com/Proxys-app/proxy-api-python) · [Node.js](https://github.com/Proxys-app/proxy-api-node) · [PHP](https://github.com/Proxys-app/proxy-api-php) · [Go](https://github.com/Proxys-app/proxy-api-go) · [Java](https://github.com/Proxys-app/proxy-api-java) · [C#](https://github.com/Proxys-app/proxy-api-csharp) · [cURL](https://github.com/Proxys-app/proxy-api-curl)
- **Navegadores antidetect:** [AdsPower](https://github.com/Proxys-app/proxy-adspower) · [BitBrowser](https://github.com/Proxys-app/proxy-bitbrowser) · [DICloak](https://github.com/Proxys-app/proxy-dicloak) · [Dolphin Anty](https://github.com/Proxys-app/proxy-dolphin-anty) · [GeeLark](https://github.com/Proxys-app/proxy-geelark) · [GoLogin](https://github.com/Proxys-app/proxy-gologin) · [HideMyAcc](https://github.com/Proxys-app/proxy-hidemyacc) · [Incogniton](https://github.com/Proxys-app/proxy-incogniton) · [ixBrowser](https://github.com/Proxys-app/proxy-ixbrowser) · [Kameleo](https://github.com/Proxys-app/proxy-kameleo) · [Linken Sphere](https://github.com/Proxys-app/proxy-linken-sphere) · [MoreLogin](https://github.com/Proxys-app/proxy-morelogin) · [Multilogin](https://github.com/Proxys-app/proxy-multilogin) · [Octo Browser](https://github.com/Proxys-app/proxy-octo-browser) · [Undetectable](https://github.com/Proxys-app/proxy-undetectable) · [Vision Browser](https://github.com/Proxys-app/proxy-vision-browser) · [VMLogin](https://github.com/Proxys-app/proxy-vmlogin)
- **Todos os exemplos:** [api-examples](https://github.com/Proxys-app/api-examples)

## Suporte

[suporte@proxys.app](mailto:suporte@proxys.app) · [Telegram](https://t.me/proxysapp_suporte) · [proxys.app](https://proxys.app)

Licença MIT.
