# Testing the live Telegram call (5 minutes)

Live Telegram call verified 2026-12-12 in the browser: `https://api.telegram.org/bot<token>/getMe` returned `"ok": true` for bot `chitti_tgram_test_bot` (id 9026864185). The server itself compiles and lists its tools.

1. In Telegram, message **@BotFather**, send `/mybots`, pick your bot,
   tap **API Token**. Copy the token shown there *right now* — if you
   revoked it earlier, the old one stopped working immediately.
2. In your own browser (don't paste the token anywhere else), open:
   `https://api.telegram.org/bot<your-full-token>/getMe`
   with no spaces, no `<` `>` brackets, and no extra `bot` word after `/bot`.
3. What you see decides what to fix:
   - `"ok": true` and your bot's username — the token is good. Run the
     server with that token and call `telegram_get_me`; it should return
     the same bot.
   - `"ok": false`, `404 Not Found` — first check the URL ends with `/getMe`. Opening `https://api.telegram.org/bot<token>` with no method also returns 404, even with a valid token — that was the cause of the 404s in testing this release. If the URL is correct and still 404, the token doesn't match that bot right now. Get a fresh one from BotFather (tap **Revoke** on the API Token page if you're unsure) and test that fresh token in the browser first, before entering it anywhere.
   - If a fresh token still says 404, make a brand-new bot with
     `/newbot` and test *its* token the same way — that tells you
     whether it's this bot or the copying.
4. Never paste the token in a chat. Enter it only as the
   `TELEGRAM_BOT_TOKEN` environment variable, or on a secure entry page.
