# UPCASE — Telegram Mini App prototype

Mobile-first case-opening game prototype with an original interface and image-based item cards.

## What's included

- `index.html` — responsive web app; case catalog, opening animation, item inventory, selling, upgrade mode, daily/contract rewards, profile and local demo save.
- `bot.py` — Telegram bot with a Web App launch button.
- `requirements.txt` — bot dependencies.

## Run the website locally

Open `index.html` in a browser. The demo stores progress in the browser's localStorage.

## Run the Telegram bot

1. Create a bot with @BotFather and copy its token.
2. Host the website on an HTTPS address (Telegram Web Apps require HTTPS).
3. Set environment variables:
   - `BOT_TOKEN` — token from @BotFather
   - `WEBAPP_URL` — public HTTPS URL of the website
4. Install dependencies with `pip install -r requirements.txt`.
5. Start with `python bot.py`.

## Important prototype notes

This is the first frontend prototype. The browser save is local to one device and is not authoritative. Before a public launch, move balances, item drops, inventory, rewards and upgrade outcomes to a backend database. Verify Telegram `initData` on the server; never trust `initDataUnsafe` or client-side balances for real account state. The game currently uses virtual demo credits only and has no deposits, cashout or real-money wagering.

## Suggested next milestone

Add a backend API + Neon Postgres, server-side Telegram Web App authentication, user profiles and synchronized inventory. Then deploy the static site and bot as separate Render services.
