---
name: browser-human-nav
description: Human-like browser navigation and form interaction with the browser tool. Use when the user wants realistic step-by-step browsing: open pages, go back/forward, click buttons/links, type text or numbers into fields, submit forms, and verify visible results after each action.
---

Use this skill for controlled, human-like browsing flows.

## Workflow

1. Open target page with `browser open`.
2. Capture `browser snapshot` (`refs: "aria"` for reliable targeting).
3. Act in small steps with `browser act`:
   - `click` for links/buttons
   - `type` / `fill` for text and numeric fields
   - `press` for Enter/Tab/Escape when needed
4. Re-snapshot after each important action.
5. Confirm what changed before the next action.
6. Summarize results as text (not screenshots).

## Navigation behavior

- Prefer natural browsing order: open page → inspect → click/type → verify.
- Use browser navigation actions when needed:
  - back to previous page
  - forward to next page
- Avoid repeated rapid clicks or duplicate submissions.
- If page state is unclear, do one short wait, then re-check with snapshot.

## Form interaction rules

- Match each input to the correct field label before typing.
- Type complete values (text, numbers, email, phone) in one pass.
- For sensitive/external submissions (purchase, post, account changes), ask user before final submit.
- After submit, verify success/error UI and report exact visible message.

## Reliability rules

- Keep actions reversible where possible.
- If refs become stale after navigation, take a new snapshot and continue.
- If blocked by login/captcha/permission prompt, stop and report blocker clearly.

## Output format

Return concise structured text:

- URL visited
- Actions performed (ordered)
- Key visible results
- Blockers (if any)
- Confidence (high/medium/low)
