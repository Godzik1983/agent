---
name: browser-use
description: Browse websites like a human using the browser tool (open pages, click UI, type in forms, navigate tabs, and extract results after real rendering). Use when static fetch is insufficient, when a site needs JavaScript/login flows, or when the user asks to interact with websites step-by-step.
---

Use this skill for real browser interaction.

## Core behavior

- Open the target site in browser tool.
- Work in small, human-like steps: open → inspect → act → verify.
- Prefer stable refs from snapshots before clicking or typing.
- Keep actions explicit and reversible when possible.

## Workflow

1. Open site with `browser open`.
2. Take `browser snapshot` (`refs: "aria"` when precision is needed).
3. Perform actions with `browser act`:
   - `click`
   - `type` / `fill`
   - `press`
   - `select`
   - occasional short `wait` only when needed
4. Re-snapshot after key actions and confirm state change.
5. Summarize what was done and what was found.

## Human-like browsing rules

- Do not spam rapid repeated clicks.
- Type complete values into the correct fields.
- Confirm navigation or form results before continuing.
- Stop and ask user before destructive or external side effects (posting, purchases, submissions to third parties).

## Extraction rules

- Prefer rendered page content from snapshot over raw HTML fetch when they differ.
- Capture key facts, prices, dates, and links from visible UI.
- Report blockers clearly: login walls, captcha, geo restrictions, permission prompts.

## Output requirement

- Final result must be **text data** read from pages (not screenshots).
- For multiple sites, return a structured text summary per site:
  - Site URL
  - Key extracted facts (bullets)
  - Important links found
  - Short note on confidence/completeness
- If data is missing due to access limits, state that explicitly in text.
