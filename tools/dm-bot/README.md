# PM Unfiltered comment-to-DM bot (free, followers only)

Cloudflare Worker (free plan). Polls the latest 8 posts for new comments every minute, so it does not need Meta's
comment webhooks (those require Advanced Access). Uses the `messages` webhook for button taps / replies.

- `worker.js` — the whole bot (paste into the Cloudflare dashboard editor, or deploy with wrangler).
- `test.mjs` — local tests with simulated Instagram data: `node test.mjs`.
- Pages: `/webhook` (Meta callback), `/privacy` (privacy policy for the Meta app), `/status?key=<VERIFY_TOKEN>` (stats + log).
- Keyword: comment "PM" (in a comment of up to 4 words) or anything containing "playbook".
- Only comments made after the bot goes live, and less than ~6.5 days old, get a DM. Each comment is handled once.
- The token is refreshed weekly by the cron (Instagram long-lived tokens last 60 days).
Setup steps: see the "DM bot setup checklist" doc.
