# Caribbean Education Database (CED)

Every Caribbean exam and course, from basic school to CSEC, CAPE, UWI and UTech (STEM), stored as the original file
and as data any AI agent can read, with free skills that teach your agent to study, quiz, build papers in the
Caribbean style, find new material and track your own VLE.

- Website: `index.html` (roadmap, search with filters, select and download for AI as `.jsonl` or `.md`).
- Data: `data/catalog.json`, built by `python3 scripts/build_catalog.py`. Format: `SCHEMA.md`.
- Skills: `skills/ced-study`, `ced-vle`, `ced-sources`, `ced-contribute`.
- Plan: `docs/PLAN.md`.

Deploy: Cloudflare Workers Builds (static assets, `wrangler.jsonc`). Connect this repo in the Cloudflare dashboard;
every push to `main` deploys.
