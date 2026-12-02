# Medi Match

Mom club's guide to Discovery. Private repo. © 2026 Yadah Brooks. All rights reserved.

- `src/index.html` – readable source. Edit this.
- `public/` – what Cloudflare serves. `public/index.html` is built from `src/` with `python3 build.py` (needs `javascript-obfuscator`).
- `wrangler.jsonc` – Cloudflare Workers static-assets config (served at medi-match.yadahbrooks.workers.dev).
