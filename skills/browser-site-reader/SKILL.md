---
name: browser-site-reader
description: Read and extract content from sites using real browser rendering (JS-heavy pages, anti-bot pages, dynamic content). Use when web_fetch is incomplete or blocked and you must open a page, wait for render, and extract visible text via browser snapshots.
---

Use browser rendering for pages that don't work with simple fetch.

## When to use

- `web_fetch` returns partial text / JS-required placeholder.
- Site requires dynamic rendering.
- Need content from visible page state.

## Workflow

1. Open page in browser tool.
2. Take snapshot (`snapshotFormat: ai`, `refs: aria` when needed).
3. Extract readable blocks from snapshot text.
4. If blocked/captcha appears, report clearly and ask user for alternate source.

## Minimal playbook

- `browser(action="open", url="...")`
- `browser(action="snapshot", targetId="...", snapshotFormat="ai")`
- If content is still loading, do one short wait via `browser(act wait)` and snapshot again.

## Output style

- Give concise summary.
- Include key links/sections found on the page.
- Mention if content may be incomplete due to login/captcha/paywall.
