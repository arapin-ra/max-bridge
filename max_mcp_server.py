# -*- coding: utf-8 -*-
"""
MCP-РјРѕСЃС‚РёРє "РђР»РёСЃР° -> MAX" вЂ” РІРµСЂСЃРёСЏ РґР»СЏ Render (Free/Starter), СЂРµРґ. 5.
Р РµРґ. 2: Р·Р°РїСѓСЃРє session manager С‡РµСЂРµР· lifespan (РёСЃРїСЂР°РІР»РµРЅРёРµ 500 РЅР° /mcp).
Р РµРґ. 3: TransportSecuritySettings - СЏРІРЅРѕРµ СЂР°Р·СЂРµС€РµРЅРёРµ РїСѓР±Р»РёС‡РЅРѕРіРѕ С…РѕСЃС‚Р° Render,
Р РµРґ. 4: СЂРѕСЃСЃРёР№СЃРєРёРµ РєРѕСЂРЅРµРІС‹Рµ СЃРµСЂС‚РёС„РёРєР°С‚С‹ (RU CA) РґРѕР±Р°РІР»РµРЅС‹ РІ РґРѕРІРµСЂРёРµ - Р±РµР· РЅРёС…
Р·Р°РїСЂРѕСЃС‹ Рє platform-api2.max.ru РїР°РґР°Р»Рё СЃ SSL CERTIFICATE_VERIFY_FAILED,
Р РµРґ. 5: РёРЅСЃС‚СЂСѓРјРµРЅС‚С‹ get_subscriptions / delete_subscription - РµСЃР»Рё РЅР° Р±РѕС‚Р°
РІРёСЃРёС‚ webhook-РїРѕРґРїРёСЃРєР° (РЅР°РїСЂРёРјРµСЂ, РѕС‚ MasterBot), long polling РїРѕ РїСЂР°РІРёР»Р°Рј MAX
РјРѕР»С‡РёС‚; РїРѕРґРїРёСЃРєСѓ РјРѕР¶РЅРѕ РїРѕСЃРјРѕС‚СЂРµС‚СЊ Рё СѓРґР°Р»РёС‚СЊ,
РёРЅР°С‡Рµ MCP SDK (>=1.10) РІРєР»СЋС‡Р°РµС‚ Р·Р°С‰РёС‚Сѓ РѕС‚ DNS rebinding Рё РѕС‚РІРµС‡Р°РµС‚ 421
"Invalid Host header" РЅР° РІСЃРµ Р·Р°РїСЂРѕСЃС‹ СЃ РїСѓР±Р»РёС‡РЅС‹Рј РёРјРµРЅРµРј.

РџРµСЂРµРјРµРЅРЅС‹Рµ РѕРєСЂСѓР¶РµРЅРёСЏ:
  MAX_BOT_TOKEN     - С‚РѕРєРµРЅ Р±РѕС‚Р° MAX (РѕР±СЏР·Р°С‚РµР»СЊРЅРѕ)
  MAX_API_BASE      - Р±Р°Р·РѕРІС‹Р№ Р°РґСЂРµСЃ API (РїРѕ СѓРјРѕР»С‡Р°РЅРёСЋ https://platform-api2.max.ru)
  MCP_SECRET_PATH   - СЃРµРєСЂРµС‚РЅР°СЏ СЃС‚СЂРѕРєР° РІ Р°РґСЂРµСЃРµ РјРѕСЃС‚РёРєР° (РѕР±СЏР·Р°С‚РµР»СЊРЅРѕ РЅР° Render)
  RENDER_EXTERNAL_HOSTNAME - Р·Р°РґР°С‘С‚СЃСЏ РїР»Р°С‚С„РѕСЂРјРѕР№ Render Р°РІС‚РѕРјР°С‚РёС‡РµСЃРєРё
  PORT              - РїРѕСЂС‚; РЅР° Render Р·Р°РґР°С‘С‚СЃСЏ РїР»Р°С‚С„РѕСЂРјРѕР№ Р°РІС‚РѕРјР°С‚РёС‡РµСЃРєРё
  ALLOWED_CHAT_IDS  - РЅРµРѕР±СЏР·Р°С‚РµР»СЊРЅРѕ: ID С‡Р°С‚РѕРІ С‡РµСЂРµР· Р·Р°РїСЏС‚СѓСЋ

РђРґСЂРµСЃ РїР»Р°РіРёРЅР°: https://<РёРјСЏ-СЃРµСЂРІРёСЃР°>.onrender.com/<MCP_SECRET_PATH>/mcp
"""
import os
import requests

PUBLIC_HOST = os.environ.get("RENDER_EXTERNAL_HOSTNAME", "max-bridge-ezcr.onrender.com")


# --- Р РѕСЃСЃРёР№СЃРєРёРµ РєРѕСЂРЅРµРІС‹Рµ СЃРµСЂС‚РёС„РёРєР°С‚С‹ (РњРёРЅС†РёС„СЂС‹ Р Р¤, РёСЃС‚РѕС‡РЅРёРє: gu-st.ru) ---
# SHA-256:
#   Root: D2:6D:2D:02:31:B7:C3:9F:92:CC:73:85:12:BA:54:10:35:19:E4:40:5D:68:B5:BD:70:3E:97:88:CA:8E:CF:31
#   Sub:  BB:BD:E2:10:3E:79:0B:99:9E:C6:2B:D0:3C:F6:25:A5:A2:E7:C3:16:E1:0A:FE:6A:49:0E:ED:EA:D8:B3:FD:9B
_RU_ROOT_CA = """
-----BEGIN CERTIFICATE-----
MIIFwjCCA6qgAwIBAgICEAAwDQYJKoZIhvcNAQELBQAwcDELMAkGA1UEBhMCUlUx
PzA9BgNVBAoMNlRoZSBNaW5pc3RyeSBvZiBEaWdpdGFsIERldmVsb3BtZW50IGFu
ZCBDb21tdW5pY2F0aW9uczEgMB4GA1UEAwwXUnVzc2lhbiBUcnVzdGVkIFJvb3Qg
Q0EwHhcNMjIwMzAxMjEwNDE1WhcNMzIwMjI3MjEwNDE1WjBwMQswCQYDVQQGEwJS
VTE/MD0GA1UECgw2VGhlIE1pbmlzdHJ5IG9mIERpZ2l0YWwgRGV2ZWxvcG1lbnQg
YW5kIENvbW11bmljYXRpb25zMSAwHgYDVQQDDBdSdXNzaWFuIFRydXN0ZWQgUm9v
dCBDQTCCAiIwDQYJKoZIhvcNAQEBBQADggIPADCCAgoCggIBAMfFOZ8pUAL3+r2n
qqE0Zp52selXsKGFYoG0GM5bwz1bSFtCt+AZQMhkWQheI3poZAToYJu69pHLKS6Q
XBiwBC1cvzYmUYKMYZC7jE5YhEU2bSL0mX7NaMxMDmH2/NwuOVRj8OImVa5s1F4U
zn4Kv3PFlDBjjSjXKVY9kmjUBsXQrIHeaqmUIsPIlNWUnimXS0I0abExqkbdrXbX
YwCOXhOO2pDUx3ckmJlCMUGacUTnylyQW2VsJIyIGA8V0xzdaeUXg0VZ6ZmNUr5Y
Ber/EAOLPb8NYpsAhJe2mXjMB/J9HNsoFMBFJ0lLOT/+dQvjbdRZoOT8eqJpWnVD
U+QL/qEZnz57N88OWM3rabJkRNdU/Z7x5SFIM9FrqtN8xewsiBWBI0K6XFuOBOTD
4V08o4TzJ8+Ccq5XlCUW2L48pZNCYuBDfBh7FxkB7qDgGDiaftEkZZfApRg2E+M9
G8wkNKTPLDc4wH0FDTijhgxR3Y4PiS1HL2Zhw7bD3CbslmEGgfnnZojNkJtcLeBH
BLa52/dSwNU4WWLubaYSiAmA9IUMX1/RpfpxOxd4Ykmhz97oFbUaDJFipIggx5sX
ePAlkTdWnv+RWBxlJwMQ25oEHmRguNYf4Zr/Rxr9cS93Y+mdXIZaBEE0KS2iLRqa
OiWBki9IMQU4phqPOBAaG7A+eP8PAgMBAAGjZjBkMB0GA1UdDgQWBBTh0YHlzlpf
BKrS6badZrHF+qwshzAfBgNVHSMEGDAWgBTh0YHlzlpfBKrS6badZrHF+qwshzAS
BgNVHRMBAf8ECDAGAQH/AgEEMA4GA1UdDwEB/wQEAwIBhjANBgkqhkiG9w0BAQsF
AAOCAgEAALIY1wkilt/urfEVM5vKzr6utOeDWCUczmWX/RX4ljpRdgF+5fAIS4vH
tmXkqpSCOVeWUrJV9QvZn6L227ZwuE15cWi8DCDal3Ue90WgAJJZMfTshN4OI8cq
W9E4EG9wglbEtMnObHlms8F3CHmrw3k6KmUkWGoa+/ENmcVl68u/cMRl1JbW2bM+
/3A+SAg2c6iPDlehczKx2oa95QW0SkPPWGuNA/CE8CpyANIhu9XFrj3RQ3EqeRcS
AQQod1RNuHpfETLU/A2gMmvn/w/sx7TB3W5BPs6rprOA37tutPq9u6FTZOcG1Oqj
C/B7yTqgI7rbyvox7DEXoX7rIiEqyNNUguTk/u3SZ4VXE2kmxdmSh3TQvybfbnXV
4JbCZVaqiZraqc7oZMnRoWrXRG3ztbnbes/9qhRGI7PqXqeKJBztxRTEVj8ONs1d
WN5szTwaPIvhkhO3CO5ErU2rVdUr89wKpNXbBODFKRtgxUT70YpmJ46VVaqdAhOZ
D9EUUn4YaeLaS8AjSF/h7UkjOibNc4qVDiPP+rkehFWM66PVnP1Msh93tc+taIfC
EYVMxjh8zNbFuoc7fzvvrFILLe7ifvEIUqSVIC/AzplM/Jxw7buXFeGP1qVCBEHq
391d/9RAfaZ12zkwFsl+IKwE/OZxW8AHa9i1p4GO0YSNuczzEm4=
-----END CERTIFICATE-----
"""

_RU_SUB_CA = """
-----BEGIN CERTIFICATE-----
MIIHQjCCBSqgAwIBAgICEAIwDQYJKoZIhvcNAQELBQAwcDELMAkGA1UEBhMCUlUx
PzA9BgNVBAoMNlRoZSBNaW5pc3RyeSBvZiBEaWdpdGFsIERldmVsb3BtZW50IGFu
ZCBDb21tdW5pY2F0aW9uczEgMB4GA1UEAwwXUnVzc2lhbiBUcnVzdGVkIFJvb3Qg
Q0EwHhcNMjIwMzAyMTEyNTE5WhcNMjcwMzA2MTEyNTE5WjBvMQswCQYDVQQGEwJS
VTE/MD0GA1UECgw2VGhlIE1pbmlzdHJ5IG9mIERpZ2l0YWwgRGV2ZWxvcG1lbnQg
YW5kIENvbW11bmljYXRpb25zMR8wHQYDVQQDDBZSdXNzaWFuIFRydXN0ZWQgU3Vi
IENBMIICIjANBgkqhkiG9w0BAQEFAAOCAg8AMIICCgKCAgEA9YPqBKOk19NFymrE
wehzrhBEgT2atLezpduB24mQ7CiOa/HVpFCDRZzdxqlh8drku408/tTmWzlNH/br
HuQhZ/miWKOf35lpKzjyBd6TPM23uAfJvEOQ2/dnKGGJbsUo1/udKSvxQwVHpVv3
S80OlluKfhWPDEXQpgyFqIzPoxIQTLZ0deirZwMVHarZ5u8HqHetRuAtmO2ZDGQn
vVOJYAjls+Hiueq7Lj7Oce7CQsTwVZeP+XQx28PAaEZ3y6sQEt6rL06ddpSdoTMp
BnCqTbxW+eWMyjkIn6t9GBtUV45yB1EkHNnj2Ex4GwCiN9T84QQjKSr+8f0psGrZ
vPbCbQAwNFJjisLixnjlGPLKa5vOmNwIh/LAyUW5DjpkCx004LPDuqPpFsKXNKpa
L2Dm6uc0x4Jo5m+gUTVORB6hOSzWnWDj2GWfomLzzyjG81DRGFBpco/O93zecsIN
3SL2Ysjpq1zdoS01CMYxie//9zWvYwzI25/OZigtnpCIrcd2j1Y6dMUFQAzAtHE+
qsXflSL8HIS+IJEFIQobLlYhHkoE3avgNx5jlu+OLYe0dF0Ykx1PGNjbwqvTX37R
Cn32NMjlotW2QcGEZhDKj+3urZizp5xdTPZitA+aEjZM/Ni71VOdiOP0igbw6asZ
2fxdozZ1TnSSYNYvNATwthNmZysCAwEAAaOCAeUwggHhMBIGA1UdEwEB/wQIMAYB
Af8CAQAwDgYDVR0PAQH/BAQDAgGGMB0GA1UdDgQWBBTR4XENCy2BTm6KSo9MI7NM
XqtpCzAfBgNVHSMEGDAWgBTh0YHlzlpfBKrS6badZrHF+qwshzCBxwYIKwYBBQUH
AQEEgbowgbcwOwYIKwYBBQUHMAKGL2h0dHA6Ly9yb3N0ZWxlY29tLnJ1L2NkcC9y
b290Y2Ffc3NsX3JzYTIwMjIuY3J0MDsGCCsGAQUFBzAChi9odHRwOi8vY29tcGFu
eS5ydC5ydS9jZHAvcm9vdGNhX3NzbF9yc2EyMDIyLmNydDA7BggrBgEFBQcwAoYv
aHR0cDovL3JlZXN0ci1wa2kucnUvY2RwL3Jvb3RjYV9zc2xfcnNhMjAyMi5jcnQw
gbAGA1UdHwSBqDCBpTA1oDOgMYYvaHR0cDovL3Jvc3RlbGVjb20ucnUvY2RwL3Jv
b3RjYV9zc2xfcnNhMjAyMi5jcmwwNaAzoDGGL2h0dHA6Ly9jb21wYW55LnJ0LnJ1
L2NkcC9yb290Y2Ffc3NsX3JzYTIwMjIuY3JsMDWgM6Axhi9odHRwOi8vcmVlc3Ry
LXBraS5ydS9jZHAvcm9vdGNhX3NzbF9yc2EyMDIyLmNybDANBgkqhkiG9w0BAQsF
AAOCAgEARBVzZls79AdiSCpar15dA5Hr/rrT4WbrOfzlpI+xrLeRPrUG6eUWIW4v
Sui1yx3iqGLCjPcKb+HOTwoRMbI6ytP/ndp3TlYua2advYBEhSvjs+4vDZNwXr/D
anbwIWdurZmViQRBDFebpkvnIvru/RpWud/5r624Wp8voZMRtj/cm6aI9LtvBfT9
cfzhOaexI/99c14dyiuk1+6QhdwKaCRTc1mdfNQmnfWNRbfWhWBlK3h4GGE9JK33
Gk8ZS8DMrkdAh0xby4xAQ/mSWAfWrBmfzlOqGyoB1U47WTOeqNbWkkoAP2ys94+s
Jg4NTkiDVtXRF6nr6fYi0bSOvOFg0IQrMXO2Y8gyg9ARdPJwKtvWX8VPADCYMiWH
h4n8bZokIrImVKLDQKHY4jCsND2HHdJfnrdL2YJw1qFskNO4cSNmZydw0Wkgjv9k
F+KxqrDKlB8MZu2Hclph6v/CZ0fQ9YuE8/lsHZ0Qc2HyiSMnvjgK5fDc3TD4fa8F
E8gMNurM+kV8PT8LNIM+4Zs+LKEV8nqRWBaxkIVJGekkVKO8xDBOG/aN62AZKHOe
GcyIdu7yNMMRihGVZCYr8rYiJoKiOzDqOkPkLOPdhtVlgnhowzHDxMHND/E2WA5p
ZHuNM/m0TXt2wTTPL7JH2YC0gPz/BvvSzjksgzU5rLbRyUKQkgU=
-----END CERTIFICATE-----
"""


def _ensure_ca_bundle():
    """РЎРѕР±РёСЂР°РµС‚ РѕР±СЉРµРґРёРЅС‘РЅРЅС‹Р№ CA-Р±Р°РЅРґР» (certifi + СЂРѕСЃСЃРёР№СЃРєРёРµ РєРѕСЂРЅРё) Рё СѓРєР°Р·С‹РІР°РµС‚ РµРіРѕ
    РґР»СЏ requests С‡РµСЂРµР· REQUESTS_CA_BUNDLE. Р’С‹Р·С‹РІР°РµС‚СЃСЏ РїСЂРё СЃС‚Р°СЂС‚Рµ РґРѕ РїРµСЂРІРѕРіРѕ Р·Р°РїСЂРѕСЃР°."""
    try:
        import certifi
    except ImportError:
        return
    import tempfile
    bundle_path = os.path.join(tempfile.gettempdir(), "ca-bundle-with-ru.pem")
    with open(bundle_path, "wb") as out:
        with open(certifi.where(), "rb") as base:
            out.write(base.read())
        out.write(b"\n" + (_RU_ROOT_CA + "\n" + _RU_SUB_CA + "\n").encode("utf-8"))
    os.environ["REQUESTS_CA_BUNDLE"] = bundle_path


_ensure_ca_bundle()


def _build_mcp():
    """РЎРѕР·РґР°С‘С‚ MCP-СЃРµСЂРІРµСЂ. Р’ РЅРѕРІС‹С… РІРµСЂСЃРёСЏС… SDK РїРµСЂРµРґР°С‘Рј TransportSecuritySettings
    СЃ СЂР°Р·СЂРµС€С‘РЅРЅС‹РјРё С…РѕСЃС‚Р°РјРё; РІ СЃС‚Р°СЂС‹С… (РµСЃР»Рё Р°СЂРіСѓРјРµРЅС‚ РЅРµ РїРѕРґРґРµСЂР¶Р°РЅ) - Р±РµР· РЅРµРіРѕ."""
    from mcp.server.fastmcp import FastMCP
    try:
        from mcp.server.transport_security import TransportSecuritySettings
        ts = TransportSecuritySettings(
            allowed_hosts=[PUBLIC_HOST, "127.0.0.1:*", "localhost:*"],
            allowed_origins=["https://" + PUBLIC_HOST,
                             "http://127.0.0.1:*", "http://localhost:*"],
        )
        return FastMCP("max-bridge", transport_security=ts)
    except TypeError:
        try:
            return FastMCP("max-bridge",
                           transport_security=None)
        except TypeError:
            return FastMCP("max-bridge")


mcp = _build_mcp()

TOKEN = os.environ.get("MAX_BOT_TOKEN", "")
API_BASE = os.environ.get("MAX_API_BASE", "https://platform-api2.max.ru").rstrip("/")
ALLOWED = {x.strip() for x in os.environ.get("ALLOWED_CHAT_IDS", "").split(",") if x.strip()}


def _call(method: str, url: str, payload=None):
    """Р—Р°РїСЂРѕСЃ Рє MAX Bot API. РђРІС‚РѕСЂРёР·Р°С†РёСЏ - Р·Р°РіРѕР»РѕРІРѕРє Authorization (query-С‚РѕРєРµРЅ Р±РѕР»СЊС€Рµ РЅРµ РїРѕРґРґРµСЂР¶РёРІР°РµС‚СЃСЏ)."""
    headers = {"Authorization": TOKEN, "Content-Type": "application/json"}
    r = requests.request(method, url, json=payload, headers=headers, timeout=60)
    if r.status_code == 401:
        r2 = requests.request(method, url, json=payload,
                              headers={"Authorization": "Bearer " + TOKEN, "Content-Type": "application/json"},
                              timeout=60)
        if r2.status_code != 401:
            return r2
    return r


def _check_target(chat_id, user_id):
    if chat_id is None and user_id is None:
        raise ValueError("РќСѓР¶РµРЅ chat_id РёР»Рё user_id")
    if chat_id is not None and ALLOWED and str(chat_id) not in ALLOWED:
        raise PermissionError(f"chat_id {chat_id} РЅРµ РІС…РѕРґРёС‚ РІ ALLOWED_CHAT_IDS")


@mcp.tool()
def send_message(chat_id: int = None, user_id: int = None, text: str = "") -> str:
    """РћС‚РїСЂР°РІРёС‚СЊ СЃРѕРѕР±С‰РµРЅРёРµ С‡РµСЂРµР· Р±РѕС‚Р° MAX. РќСѓР¶РµРЅ chat_id РР›Р user_id. РўРµРєСЃС‚ РґРѕ 4000 СЃРёРјРІРѕР»РѕРІ."""
    _check_target(chat_id, user_id)
    params = {}
    if chat_id is not None:
        params["chat_id"] = chat_id
    if user_id is not None:
        params["user_id"] = user_id
    from urllib.parse import urlencode
    url = f"{API_BASE}/messages?{urlencode(params)}"
    r = _call("POST", url, {"text": text})
    ok = r.status_code == 200
    return "РћРўРџР РђР’Р›Р•РќРћ\n" + r.text[:1000] if ok else f"РћРЁРР‘РљРђ {r.status_code}\n" + r.text[:1000]


@mcp.tool()
def get_updates(marker: int = None, limit: int = 20, timeout: int = 10) -> str:
    """РџРѕР»СѓС‡РёС‚СЊ РїРѕСЃР»РµРґРЅРёРµ РІС…РѕРґСЏС‰РёРµ СЃРѕР±С‹С‚РёСЏ Р±РѕС‚Р° (С‡С‚РѕР±С‹ СѓР·РЅР°С‚СЊ chat_id Р°РґСЂРµСЃР°С‚Р°).
    marker=None - СЃРµСЂРІРµСЂ РѕС‚РґР°С‘С‚ РЅР°РєРѕРїРёРІС€РёРµСЃСЏ СЃРѕР±С‹С‚РёСЏ СЃ РЅР°С‡Р°Р»Р° РѕС‡РµСЂРµРґРё."""
    from urllib.parse import urlencode
    params = {"limit": limit, "timeout": timeout}
    if marker is not None:
        params["marker"] = marker
    url = f"{API_BASE}/updates?{urlencode(params)}"
    r = _call("GET", url)
    if r.status_code != 200:
        return f"РћРЁРР‘РљРђ {r.status_code}\n" + r.text[:1000]
    return r.text[:8000]


@mcp.tool()
def get_subscriptions() -> str:
    """РЎРїРёСЃРѕРє webhook-РїРѕРґРїРёСЃРѕРє Р±РѕС‚Р° (РµСЃР»Рё РїРѕРґРїРёСЃРєР° РµСЃС‚СЊ, long polling РјРѕР»С‡РёС‚)."""
    r = _call("GET", f"{API_BASE}/subscriptions")
    if r.status_code != 200:
        return f"РћРЁРР‘РљРђ {r.status_code}\n" + r.text[:1000]
    return r.text[:4000]


@mcp.tool()
def delete_subscription(url: str) -> str:
    """РЈРґР°Р»РёС‚СЊ webhook-РїРѕРґРїРёСЃРєСѓ РїРѕ РµС‘ URL (РїРѕСЃР»Рµ СЌС‚РѕРіРѕ long polling Р·Р°СЂР°Р±РѕС‚Р°РµС‚)."""
    from urllib.parse import urlencode
    r = _call("DELETE", f"{API_BASE}/subscriptions?{urlencode({'url': url})}")
    if r.status_code != 200:
        return f"РћРЁРР‘РљРђ {r.status_code}\n" + r.text[:1000]
    return "РџРћР”РџРРЎРљРђ РЈР”РђР›Р•РќРђ\n" + r.text[:2000]


@mcp.tool()
def get_bot_info() -> str:
    """РРЅС„РѕСЂРјР°С†РёСЏ Рѕ Р±РѕС‚Рµ: РїСЂРѕРІРµСЂРєР° С‚РѕРєРµРЅР°."""
    r = _call("GET", f"{API_BASE}/me")
    if r.status_code != 200:
        return f"РћРЁРР‘РљРђ {r.status_code}\n" + r.text[:1000]
    return r.text[:1000]


def _run():
    try:
        inner = mcp.streamable_http_app()
    except AttributeError:
        mcp.run(transport="streamable-http")
        return

    from contextlib import asynccontextmanager
    from starlette.applications import Starlette
    from starlette.routing import Mount, Route
    from starlette.responses import PlainTextResponse
    import uvicorn

    def _health(_request):
        return PlainTextResponse("MAX bridge OK")

    path = os.environ.get("MCP_SECRET_PATH", "mcp")

    @asynccontextmanager
    async def _lifespan(_app):
        # РћР±СЏР·Р°С‚РµР»СЊРЅРѕ: Р·Р°РїСѓСЃРє session manager РІРЅСѓС‚СЂРµРЅРЅРµРіРѕ MCP-РїСЂРёР»РѕР¶РµРЅРёСЏ.
        # Р‘РµР· СЌС‚РѕРіРѕ РІСЃРµ Р·Р°РїСЂРѕСЃС‹ Рє MCP-РїСѓС‚Рё РІРѕР·РІСЂР°С‰Р°СЋС‚ 500.
        async with mcp.session_manager.run():
            yield

    app = Starlette(
        routes=[Route("/", _health), Mount("/" + path, app=inner)],
        lifespan=_lifespan,
    )
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))


if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("Р—Р°РґР°Р№С‚Рµ РїРµСЂРµРјРµРЅРЅСѓСЋ РѕРєСЂСѓР¶РµРЅРёСЏ MAX_BOT_TOKEN")
    if os.environ.get("MCP_SECRET_PATH", "") in ("", "mcp"):
        raise SystemExit("Р—Р°РґР°Р№С‚Рµ РїРµСЂРµРјРµРЅРЅСѓСЋ РѕРєСЂСѓР¶РµРЅРёСЏ MCP_SECRET_PATH (СЃРµРєСЂРµС‚РЅР°СЏ СЃС‚СЂРѕРєР°)")
    _run()
