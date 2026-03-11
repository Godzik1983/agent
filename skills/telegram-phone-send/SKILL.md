---
name: telegram-phone-send
description: Send Telegram messages by phone number and pre-check whether the number is registered in Telegram plus the account username/display name via Telegram client API (Telethon). Use when user asks to message by phone (not @username/chat_id), verify Telegram registration for a number, or resolve phone→Telegram profile before sending.
---

Use this skill to verify a phone number in Telegram and send a message to that account.

## Important limits

- Use a **Telegram user account session** (Telethon), not bot-only API.
- Bot API cannot reliably resolve arbitrary phone numbers.
- Number lookup works by temporary contact import, then cleanup.
- Respect privacy and local laws when checking numbers.

## Prerequisites

Set env vars:

- `TG_API_ID`
- `TG_API_HASH`
- `TG_SESSION` (optional, default: `openclaw_phone_sender`)

Install dependency if missing:

```bash
python3 -m venv .venv
.venv/bin/pip install telethon
```

## Workflow

1. Normalize phone to E.164 format (`+<countrycode><number>`).
2. Run checker:

```bash
python3 skills/telegram-phone-send/scripts/send_by_phone.py check --phone "+79001234567"
```

3. If `registered=true`, send message:

```bash
python3 skills/telegram-phone-send/scripts/send_by_phone.py send --phone "+79001234567" --message "Привет!"
```

4. Return concise result:
   - registered/not registered
   - username (if present)
   - display name
   - sent/not sent + error (if failed)

## Safety rules

- Do not spam or bulk-send.
- Ask for confirmation before sending to many numbers.
- Do not store imported contacts; script auto-deletes temporary contact.
