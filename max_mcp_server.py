# -*- coding: utf-8 -*-
"""
MCP-РјРѕСЃС‚РёРє "РђР»РёСЃР° -> MAX" вЂ” РІРµСЂСЃРёСЏ РґР»СЏ Render (Free/Starter), СЂРµРґ. 3.
Р РµРґ. 2: Р·Р°РїСѓСЃРє session manager С‡РµСЂРµР· lifespan (РёСЃРїСЂР°РІР»РµРЅРёРµ 500 РЅР° /mcp).
Р РµРґ. 3: TransportSecuritySettings - СЏРІРЅРѕРµ СЂР°Р·СЂРµС€РµРЅРёРµ РїСѓР±Р»РёС‡РЅРѕРіРѕ С…РѕСЃС‚Р° Render,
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
def get_updates(marker: int = 0, limit: int = 10) -> str:
    """РџРѕР»СѓС‡РёС‚СЊ РїРѕСЃР»РµРґРЅРёРµ РІС…РѕРґСЏС‰РёРµ СЃРѕР±С‹С‚РёСЏ Р±РѕС‚Р° (С‡С‚РѕР±С‹ СѓР·РЅР°С‚СЊ chat_id Р°РґСЂРµСЃР°С‚Р°)."""
    from urllib.parse import urlencode
    url = f"{API_BASE}/updates?{urlencode({'marker': marker, 'limit': limit, 'timeout': 0})}"
    r = _call("GET", url)
    if r.status_code != 200:
        return f"РћРЁРР‘РљРђ {r.status_code}\n" + r.text[:1000]
    return r.text[:6000]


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
