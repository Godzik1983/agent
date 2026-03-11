#!/usr/bin/env python3
import argparse
import asyncio
import json
import os
import re
import sys


def _normalize_phone(phone: str) -> str:
    p = re.sub(r"[^\d+]", "", phone.strip())
    if p.startswith("00"):
        p = "+" + p[2:]
    if not p.startswith("+"):
        raise ValueError("Phone must be in E.164 format, e.g. +79001234567")
    if not re.fullmatch(r"\+\d{7,15}", p):
        raise ValueError("Invalid E.164 phone format")
    return p


async def _run(args):
    try:
        from telethon import TelegramClient
        from telethon.tl.functions.contacts import ImportContactsRequest, DeleteContactsRequest
        from telethon.tl.types import InputPhoneContact
    except Exception:
        print(json.dumps({"ok": False, "error": "telethon_not_installed"}, ensure_ascii=False))
        return 2

    api_id = os.getenv("TG_API_ID")
    api_hash = os.getenv("TG_API_HASH")
    session = os.getenv("TG_SESSION", "openclaw_phone_sender")

    if not api_id or not api_hash:
        print(json.dumps({"ok": False, "error": "missing_env", "required": ["TG_API_ID", "TG_API_HASH"]}, ensure_ascii=False))
        return 2

    phone = _normalize_phone(args.phone)

    client = TelegramClient(session, int(api_id), api_hash)
    await client.start()

    imported_user = None
    try:
        contact = InputPhoneContact(client_id=0, phone=phone, first_name="Temp", last_name="Lookup")
        res = await client(ImportContactsRequest([contact]))

        if not res.users:
            print(json.dumps({
                "ok": True,
                "registered": False,
                "phone": phone,
                "username": None,
                "display_name": None,
                "sent": False,
            }, ensure_ascii=False))
            return 0

        imported_user = res.users[0]
        username = getattr(imported_user, "username", None)
        display_name = " ".join(x for x in [getattr(imported_user, "first_name", ""), getattr(imported_user, "last_name", "")] if x).strip() or None

        if args.command == "check":
            print(json.dumps({
                "ok": True,
                "registered": True,
                "phone": phone,
                "username": username,
                "display_name": display_name,
                "sent": False,
            }, ensure_ascii=False))
            return 0

        await client.send_message(imported_user.id, args.message)
        print(json.dumps({
            "ok": True,
            "registered": True,
            "phone": phone,
            "username": username,
            "display_name": display_name,
            "sent": True,
        }, ensure_ascii=False))
        return 0

    except Exception as e:
        print(json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False))
        return 1
    finally:
        try:
            if imported_user is not None:
                await client(DeleteContactsRequest(id=[imported_user.id]))
        except Exception:
            pass
        await client.disconnect()


def main():
    parser = argparse.ArgumentParser(description="Check Telegram registration by phone and optionally send message")
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser("check", help="Check if phone is registered in Telegram")
    p_check.add_argument("--phone", required=True)

    p_send = sub.add_parser("send", help="Check + send message")
    p_send.add_argument("--phone", required=True)
    p_send.add_argument("--message", required=True)

    args = parser.parse_args()
    code = asyncio.run(_run(args))
    sys.exit(code)


if __name__ == "__main__":
    main()
