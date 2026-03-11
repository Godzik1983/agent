---
name: daily-tech-digest
description: Build a daily Telegram digest from a fixed list of public channels. Use when user asks for scheduled daily summaries (morning/evening), with sections, item limits, links, and short bullets.
---

Generate a concise daily digest from specified Telegram channels.

## Briefing template

Use this structure:

```json
{
  "briefing": {
    "name": "Daily Tech Digest",
    "schedule": "0 20 * * *",
    "channels": ["telegram"],
    "sources": [
      { "type": "telegram", "id": "@techcrunch" },
      { "type": "telegram", "id": "@wired" },
      { "type": "telegram", "id": "@techmeme" }
    ],
    "format": {
      "sections": [
        { "name": "🔥 Главное за день", "max_items": 3 },
        { "name": "📱 Технологии", "max_items": 5 },
        { "name": "💼 Бизнес", "max_items": 3 }
      ],
      "include_links": true,
      "max_summary_length": 200
    }
  }
}
```

## Execution workflow

1. Fetch recent posts from each source using public Telegram web view (`https://t.me/s/<channel>`).
2. Keep only posts from the last 24h (or user-specified window).
3. Cluster items by topic (main/technology/business).
4. Produce sectioned digest with limits from briefing.
5. Keep each bullet brief (<= `max_summary_length`).
6. Include direct links when available.

## Output format

- Title with date.
- Three sections in configured order.
- Numbered bullets per section.
- If not enough items, write "Сегодня без заметных обновлений".
