#!/usr/bin/env python3
"""Telegram Bot API -> MCP server (stdio, zero dependencies).

Why Telegram first: it is the strongest of the gaps Harish found.
- No Telegram connector exists in Muse (checked 2026-12-11).
- Official Bot API, free, token auth via @BotFather -- no OAuth app,
  no paid tier, no approval process. Bot API 10.5 (Nov 2026).
- Base URL: https://api.telegram.org/bot<token>/<method>
- Every response is JSON: {"ok": true, "result": ...} or
  {"ok": false, "description": ..., "error_code": ...}

Usage:
    export TELEGRAM_BOT_TOKEN="123456:ABC-..."
    python3 telegram_mcp_server.py

Then point any MCP client at it (stdio transport). Tools that only
list themselves work without a token; calls that hit Telegram need one.
Get a token: in Telegram, message @BotFather and send /newbot.

Sell / share as: a standalone MCP server on GitHub / MCP registry.
Buyers bring their own bot token -- you never ship or store theirs.
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

API_BASE = "https://api.telegram.org"

TOOLS = [
    {
        "name": "telegram_get_me",
        "description": "Check the bot token works and return the bot's id, username and name.",
        "inputSchema": {"type": "object", "properties": {}, "required": []},
    },
    {
        "name": "telegram_send_message",
        "description": "Send a text message from the bot to a chat, group or channel. chat_id can be a numeric id or @channelusername. Text is up to 4096 characters. The recipient must have started the bot first (bots cannot message users first).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "chat_id": {"type": ["string", "integer"], "description": "Chat id or @username"},
                "text": {"type": "string", "description": "Message text, max 4096 chars"},
            },
            "required": ["chat_id", "text"],
        },
    },
    {
        "name": "telegram_get_updates",
        "description": "Poll messages sent to the bot. Returns recent updates; each update's message.chat.id is the chat_id to reply to.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "description": "Max updates, 1-100", "default": 10},
                "timeout": {"type": "integer", "description": "Long-poll seconds, 0-50", "default": 0},
            },
            "required": [],
        },
    },
    {
        "name": "telegram_get_chat",
        "description": "Get info about a chat, group or channel by id or @username.",
        "inputSchema": {
            "type": "object",
            "properties": {"chat_id": {"type": ["string", "integer"]}},
            "required": ["chat_id"],
        },
    },
    {
        "name": "telegram_send_photo",
        "description": "Send a photo from a public URL, with an optional caption.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "chat_id": {"type": ["string", "integer"]},
                "photo": {"type": "string", "description": "Public image URL or file_id"},
                "caption": {"type": "string"},
            },
            "required": ["chat_id", "photo"],
        },
    },
]


def call_telegram(method, params):
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not set. Message @BotFather, send /newbot, and export the token it gives you.")
    url = f"{API_BASE}/bot{token}/{method}"
    body = json.dumps(params).encode()
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read())
    except urllib.error.HTTPError as e:
        payload = json.loads(e.read() or b"{}")
        raise RuntimeError(f"Telegram HTTP {e.code}: {payload.get('description', 'unknown error')}")
    if not payload.get("ok"):
        raise RuntimeError(f"Telegram error {payload.get('error_code')}: {payload.get('description')}")
    return payload["result"]


def handle(request):
    method = request.get("method")
    req_id = request.get("id")
    if method == "initialize":
        return {"protocolVersion": "2025-03-26",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "telegram-bot-mcp", "version": "0.1.0"}}
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": TOOLS}
    if method == "tools/call":
        params = request.get("params", {})
        name = params.get("name")
        args = params.get("arguments") or {}
        tool_methods = {
            "telegram_get_me": ("getMe", {}),
            "telegram_send_message": ("sendMessage", args),
            "telegram_get_updates": ("getUpdates", {"limit": args.get("limit", 10), "timeout": args.get("timeout", 0)}),
            "telegram_get_chat": ("getChat", args),
            "telegram_send_photo": ("sendPhoto", args),
        }
        if name not in tool_methods:
            raise RuntimeError(f"Unknown tool: {name}")
        tg_method, tg_params = tool_methods[name]
        result = call_telegram(tg_method, tg_params)
        return {"content": [{"type": "text", "text": json.dumps(result, indent=2)}]}
    if method and method.startswith("notifications/"):
        return None
    raise RuntimeError(f"Unsupported method: {method}")


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            request = json.loads(line)
            result = handle(request)
            if request.get("id") is not None:
                sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": request["id"], "result": result}) + "\n")
                sys.stdout.flush()
        except Exception as e:  # keep the stdio loop alive; report per-request
            try:
                req_id = json.loads(line).get("id")
            except Exception:
                req_id = None
            if req_id is not None:
                sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": req_id, "error": {"code": -32603, "message": str(e)}}) + "\n")
                sys.stdout.flush()


if __name__ == "__main__":
    main()
