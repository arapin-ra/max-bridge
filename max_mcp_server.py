# -*- coding: utf-8 -*-
"""
MCP-мостик "Алиса -> MAX" — версия для Render (Free/Starter).
Отличие от базовой версии: корневой адрес "/" отвечает 200 "MAX bridge OK" —
Render использует его как health-check при деплое.

Переменные окружения:
  MAX_BOT_TOKEN     - токен бота MAX (обязательно)
  MAX_API_BASE      - базовый адрес API (по умолчанию https://platform-api2.max.ru)
  MCP_SECRET_PATH   - секретная строка в адресе мостика (обязательно на Render)
  PORT              - порт; на Render задаётся платформой автоматически
  ALLOWED_CHAT_IDS  - необязательно: ID чатов через запятую

Адрес плагина: https://<имя-сервиса>.onrender.com/<MCP_SECRET_PATH>/mcp
"""
import os
import requests
from mcp.server.fastmcp import FastMCP

TOKEN = os.environ.get("MAX_BOT_TOKEN", "")
API_BASE = os.environ.get("MAX_API_BASE", "https://platform-api2.max.ru").rstrip("/")
ALLOWED = {x.strip() for x in os.environ.get("ALLOWED_CHAT_IDS", "").split(",") if x.strip()}

mcp = FastMCP("max-bridge")


def _call(method: str, url: str, payload=None):
    """Запрос к MAX Bot API. Авторизация - заголовок Authorization (query-токен больше не поддерживается)."""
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
        raise ValueError("Нужен chat_id или user_id")
    if chat_id is not None and ALLOWED and str(chat_id) not in ALLOWED:
        raise PermissionError(f"chat_id {chat_id} не входит в ALLOWED_CHAT_IDS")


@mcp.tool()
def send_message(chat_id: int = None, user_id: int = None, text: str = "") -> str:
    """Отправить сообщение через бота MAX. Нужен chat_id ИЛИ user_id. Текст до 4000 символов."""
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
    return "ОТПРАВЛЕНО\n" + r.text[:1000] if ok else f"ОШИБКА {r.status_code}\n" + r.text[:1000]


@mcp.tool()
def get_updates(marker: int = 0, limit: int = 10) -> str:
    """Получить последние входящие события бота (чтобы узнать chat_id адресата)."""
    from urllib.parse import urlencode
    url = f"{API_BASE}/updates?{urlencode({'marker': marker, 'limit': limit, 'timeout': 0})}"
    r = _call("GET", url)
    if r.status_code != 200:
        return f"ОШИБКА {r.status_code}\n" + r.text[:1000]
    return r.text[:6000]


@mcp.tool()
def get_bot_info() -> str:
    """Информация о боте: проверка токена."""
    r = _call("GET", f"{API_BASE}/me")
    if r.status_code != 200:
        return f"ОШИБКА {r.status_code}\n" + r.text[:1000]
    return r.text[:1000]


def _run():
    try:
        app = mcp.streamable_http_app()
    except AttributeError:
        mcp.run(transport="streamable-http")
        return
    from starlette.applications import Starlette
    from starlette.routing import Mount, Route
    from starlette.responses import PlainTextResponse
    import uvicorn

    def _health(_request):
        return PlainTextResponse("MAX bridge OK")

    path = os.environ.get("MCP_SECRET_PATH", "mcp")
    app = Starlette(routes=[Route("/", _health), Mount("/" + path, app=app)])
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))


if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("Задайте переменную окружения MAX_BOT_TOKEN")
    if os.environ.get("MCP_SECRET_PATH", "") in ("", "mcp"):
        raise SystemExit("Задайте переменную окружения MCP_SECRET_PATH (секретная строка)")
    _run()
