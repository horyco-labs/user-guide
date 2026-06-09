# User Guide Documentation — Progress

**Completed:** 2026-06-08 (single end-to-end pass)  
**Content restructure:** 2026-06-08 (v3) — merge duplicates, job-based pages, honesty upfront  
**Public launch prep:** 2026-06-08 — brand theme, navigation, Mintlify features, CI, GitHub remote  
**Scope:** ~52 MDX pages × 4 locales + `docs.json` — text-first; screenshot pipeline documented in `images/README.md`.

## v5 i18n complete (2026-06-08)

1. **Locales** — `en` (root), `ru/`, `uz/` (new), `tr/` — 208 MDX files, 52 pages each
2. **Pipeline** — `batch-translate.py`, `i18n-check.py`, `translate-missing.py`, `apply-glossary-fixes.py`, `glossary.json`
3. **CI** — `npm run i18n:check` in GitHub Actions before broken-link check
4. **English source fixes** — Overview title, limitations (cash drawer, analytics export), roles-permissions user-facing copy
5. **Human review** — tracked in `_issues-found.md` § i18n (POS + help priority for uz/ru/tr)

## v4 public-ready (2026-06-08)

1. **Brand** — dark `#1A1615` + emerald accent, Geist font, Horyco logos, OG image
2. **Navigation** — journey sidebar + Reference subgroups + all playbooks + What's new tab
3. **Mintlify features** — contextual AI menu, SEO, redirects, navbar CTA, footer socials
4. **CI** — `npm run check` + GitHub Actions broken-link workflow
5. **Remote** — `github.com/horyco-labs/user-guide` (push to `main` → connect Mintlify)

## v3 content principles

1. **One canonical page per topic** — refunds troubleshooting, onboarding pitfalls, KDS setup, cash drawer, multi-device sync merged into parent pages
2. **Train the rule, not the menu** — e.g. reprint → Check history; refund → Orders → Paid
3. **Known limitations in Start here** — owners see what's not live before buying hardware
4. **Playbooks index = go-live checklist** — not a separate orphan page
5. **Fewer files, same coverage** — 11 pages deleted after content absorbed

## Sidebar (~52 pages in nav)

Start here · Set up (Admin) + Reference · Run service (POS) + Reference · Equipment · Venue guides (10 playbooks) · Help · What's new

## Product issues

See `_issues-found.md` for code fixes still open.
