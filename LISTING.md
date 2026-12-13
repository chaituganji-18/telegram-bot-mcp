# telegram-bot-mcp — Telegram Bot API connector as an MCP server

**Let your AI agent use Telegram. Send messages and photos, read replies, and check your bot — from any MCP client.**

Free, open-source code (MIT). No dependencies, no paid tier, no OAuth app. You bring your own bot token from @BotFather.

> GitHub: chaituganji-18 — Contact for paid setup: gcreddy.reddy68@gmail.com

## What it does

Point any MCP client at this server and your agent can:

- Check the bot works
- Send a text message to a chat, group, or channel
- Send a photo from a public URL
- Read messages sent to the bot
- Get info about a chat, group, or channel

Perfect for shops, communities, and creators who want a Telegram bot that an AI agent can drive — alerts, replies, announcements, and simple automation, without building the integration yourself.

## Tools (5)

| Tool | What it does |
| --- | --- |
| `telegram_get_me` | Check the token works; returns the bot's id, username and name. |
| `telegram_send_message` | Send text up to 4,096 characters, by chat id or @username. |
| `telegram_send_photo` | Send a photo from a public URL or file_id, with an optional caption. |
| `telegram_get_updates` | Poll messages sent to the bot. Each update's `message.chat.id` is the chat id to reply to. |
| `telegram_get_chat` | Get info about a chat, group, or channel. |

## Install — 2 minutes

1. In Telegram, message **@BotFather** and send `/newbot`. Pick a name, then a username ending in `bot`. BotFather gives you a token.
2. Run the server:
   ```bash
   export TELEGRAM_BOT_TOKEN="your-token-here"
   python3 telegram_mcp_server.py
   ```
   Python 3.8+ only. No packages to install.
3. Add it to your MCP client:
   ```json
   {
     "mcpServers": {
       "telegram-bot": {
         "command": "python3",
         "args": ["/path/to/telegram_mcp_server.py"],
         "env": { "TELEGRAM_BOT_TOKEN": "your-token-here" }
       }
     }
   }
   ```

Try `telegram_get_me` first. Then message your bot in Telegram (`/start`), run `telegram_get_updates` to get your chat id, and `telegram_send_message` to reply to yourself.

## Requirements

- Python 3.8+
- A Telegram bot token from @BotFather — free
- An MCP client that supports stdio transport

## Price

**Code: Free — MIT licensed.**
Download it, use it, change it. No licence fee.

**Paid setup: from $149**
Want it set up for *your* bot, group, or shop, without doing the setup yourself? Contact gcreddy.reddy68@gmail.com for a fixed-price setup — your bot wired up, tested, and documented. Custom builds and extra tools quoted separately.

## Two Telegram rules, not bugs

- **Bots can't message first.** A user has to start the bot, or add it to a group / channel as admin, before it can write to them.
- **Keep the token secret like a password.** You never ship or store anyone else's token. If a token leaks, revoke it in BotFather with `/revoke`.

## Status

v0.1.0 — Server compiles, answers `initialize` and `tools/list`, and fails cleanly when no token is set. Verify the live call with your own token using `telegram_get_me` — it should return `"ok": true` and your bot's username. See `TESTING.md` in the repo.

## Get it

GitHub: `https://github.com/chaituganji-18/telegram-bot-mcp`
Official MCP Registry, Glama, and other directories — listing in progress.

Telegram Bot API: https://core.telegram.org/bots/api
