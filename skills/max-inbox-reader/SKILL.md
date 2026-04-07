---
name: max-inbox-reader
description: Check unread and recent messages in MAX Web folders "Все" and "New", read visible incoming messages, and return a concise list in format "<sender>: <message>". Use when user asks to check MAX inbox, unread chats, or summarize latest messages from folders "Все" and "New".
---

Use this skill to quickly inspect MAX Web inbox and report messages as a clean list.

## Output format

Return only message lines in this format:

- `<Кто отправил>: <текст сообщения>`

If no messages are found, return:

- `Новых сообщений нет.`

## Workflow

1. Open `https://web.max.ru/` in browser tool (host target).
2. Ensure session is logged in (if login wall/QR appears, report blocker and stop).
3. Open folder **"Все"** and inspect chat list.
4. Open folder **"New"** and inspect chat list.
5. Collect visible incoming snippets from both folders.
6. Deduplicate repeated items (same sender + same text).
7. Return final list in required format.

## Extraction rules

- Prefer unread chats first.
- Use only visible text from chat previews or opened chat if needed.
- Do not invent or rewrite message text.
- Keep original sender name spelling.
- Ignore service labels/icons unless they are the sender name.

## Safety and scope

- Read-only by default: do not send messages unless explicitly asked.
- Do not delete/mark/archive chats.
- If page is unavailable, report the blocker briefly.
