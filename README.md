<!-- mcp-name: io.github.chaituganji-18/telegram-bot-mcp -->
# telegram-bot-mcp

A Telegram Bot API connector as an MCP server — no dependencies, no paid tier, no OAuth app. Point any MCP client at it, give it a bot token from @BotFather, and let an agent check the bot, send messages and photos, and read incoming messages.

## Why this exists

Telegram has an official, free Bot API, and there was no Telegram connector in Muse when this was built (checked 2026-12-11). This fills that gap as a standalone MCP server you can run anywhere, not just inside Muse.

## Quick start

1. In Telegram, message **@BotFather** and send `/newbot`. Pick a display name, then a username ending in `bot`. BotFather replies with a token like `110201543:AAHdqT...`
2. Run the server:
   ```bash
   export TELEGRAM_BOT_TOKEN="110201543:AAHdqT..."
   python3 telegram_mcp_server.py
   ```
   Python 3.8+ only. No packages to install.
3. Point your MCP client at it with stdio transport, e.g.:
   ```json
   {
     "mcpServers": {
       "telegram-bot": {
         "command": "python3",
         "args": ["/path/to/telegram_mcp_server.py"],
         "env": { "TELEGRAM_BOT_TOKEN": "110201543:AAHdqT..." }
       }
     }
   }
   ```

## Tools

| Tool | What it does |
| --- | --- |
| `telegram_get_me` | Check the token works; returns the bot's id, username and name. |
| `telegram_send_message` | Send text (up to 4,096 chars) to a chat, group or channel by id or @username. |
| `telegram_get_updates` | Poll messages sent to the bot. Each update's `message.chat.id` is the chat id to reply to. |
| `telegram_get_chat` | Get info about a chat, group or channel. |
| `telegram_send_photo` | Send a photo from a public URL or file_id, with an optional caption. |

Try `telegram_get_me` first. Then message your bot in Telegram (`/start`), run `telegram_get_updates` to get your chat id, and `telegram_send_message` to reply to yourself.

## Two Telegram rules, not bugs

- **Bots can't message first.** A user has to start the bot, or add it to a group / channel as admin, before it can write to them.
- **Keep the token secret like a password.** Buyers bring their own token — you never ship or store anyone else's. If a token leaks, revoke it in BotFather with `/revoke`.

## Status

- v0.1.0 — MCP server compiles, answers `initialize` and `tools/list`, and fails cleanly when no token is set.
- Live Telegram call verified 2026-12-12 in the browser: `https://api.telegram.org/bot<token>/getMe` returned `"ok": true` for bot `chitti_tgram_test_bot` (id 9026864185). See `TESTING.md` — the test URL must end with `/getMe`, otherwise Telegram returns 404.

## Selling / sharing

MIT licensed — see `LICENSE`. Share it free on GitHub / the MCP registry for reputation and leads, or sell it as a paid setup for shops and communities that want a Telegram bot without doing the setup themselves. A paid version could add webhooks, scheduled posts and a dashboard; this v0.1.0 is the free, working core.

## Sources

- Telegram Bot API: https://core.telegram.org/bots/api
