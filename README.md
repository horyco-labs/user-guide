# Horyco Help — public user guide

End-user and staff-facing documentation for Horyco: the **Admin dashboard** (back office) and the **POS app** (tablet). Task-oriented, plain-language, non-technical.

**Live site:** [docs.horyco.com](https://docs.horyco.com) (Mintlify hosted)  
**Repo:** [github.com/horyco-labs/user-guide](https://github.com/horyco-labs/user-guide)

## What this repo is

| | |
| --- | --- |
| **Audience** | Restaurant owners, managers, cashiers, kitchen staff |
| **Format** | Mintlify `.mdx` pages + [`docs.json`](docs.json) navigation |
| **Scope** | Launch-target product state; deferred features marked "coming soon" |
| **Internal docs** | [horyco-docs](https://github.com/horyco-labs/docs) stays private (engineering) |

> **Content philosophy:** Docs should be easier than the product. One canonical page per topic. Train rules staff need (`reprint` vs `refund`). [Known limitations](/help/known-limitations) in Start here so owners aren't surprised.

## Preview locally

```bash
npm install
npm run dev
```

Open **http://localhost:3000** when the preview is ready.

One-off without installing dependencies:

```bash
npx mintlify@latest dev
```

## Languages

The guide ships in **English** (canonical, repo root), **Russian** (`ru/`), **Uzbek** (`uz/`), and **Turkish** (`tr/`). Mintlify language switcher is configured in [`docs.json`](docs.json).

| Locale | Folder | Product alignment |
| --- | --- | --- |
| `en` | `*.mdx` at root | POS + Admin |
| `ru` | `ru/` | POS + Admin |
| `uz` | `uz/` | POS + Admin (primary market) |
| `tr` | `tr/` | Guide only (product has no `tr` yet) |

## Validate before publishing

```bash
pip install -r requirements.txt
npm run i18n:check   # locale parity + glossary violations
npm run check        # broken internal links
```

## Translation quality policy

**Do not trust batch machine translation alone.** Google Translate via `batch-translate.py` produces drafts only — it can leave English scaffolds, mistranslate POS terms (`Charge` → «Зарядить», `Zarj`), and miss product UI labels.

| Gate | Command | What it proves |
| --- | --- | --- |
| **Completeness** | `npm run i18n:check` | No English body / missing locale files (strict heuristics) |
| **Deep quality** | `npm run i18n:audit` | Glossary violations, ARB term alignment, writes `scripts/i18n/audit-report.json` |
| **Source of truth for UI labels** | `app_*.arb` + `npm run i18n:extract-glossary` | POS tab names, Charge, Check history match the live app |

**Trusted workflow:**

1. Edit English `.mdx` (canonical).
2. Run `npm run i18n:missing -- --lang ru,uz,tr` — MT **draft** only.
3. Run `npm run i18n:glossary` — fix known bad patterns.
4. Run `npm run i18n:check` — must pass (no English scaffolds).
5. Run `npm run i18n:audit` — review `audit-report.json`; fix **major** issues manually.
6. **Human review** required for POS + help (see `_issues-found.md` § i18n) before calling a locale production-ready.

When unsure of a term, check [product ARB files](../horyco-pos/lib/l10n/) or Uzbek/Russian hospitality POS usage (e.g. *buyurtma*, *to'lov*, *oshxona*, *chek* — not literal MT of English jargon).

## i18n workflow (when editing English pages)

1. Edit the English `.mdx` at the repo root.
2. Propagate drafts: `npm run i18n:missing -- --lang ru,uz,tr` then `npm run i18n:glossary`.
3. Validate: `npm run i18n:check` → `npm run i18n:audit` → `npm run check`.
4. New pages: `npm run i18n:scaffold` then `npm run i18n:nav`.

Scripts: [`scripts/`](scripts/). Glossary: [`scripts/i18n/glossary.json`](scripts/i18n/glossary.json).

## Publish to docs.horyco.com

### 1. Connect GitHub to Mintlify

1. Push this repo to GitHub (e.g. `horyco-labs/user-guide` or your org).
2. Sign in at [mintlify.com](https://mintlify.com) → **New project** → connect the GitHub repo.
3. Mintlify auto-detects `docs.json` and deploys on every push to `main`.

### 2. Custom domain

In Mintlify dashboard → **Settings → Domains**:

| Record | Value |
| --- | --- |
| **CNAME** | `docs` → Mintlify-provided hostname (e.g. `cname.mintlify.app`) |

Remove any conflicting A/CNAME records for `docs.horyco.com`.

### 3. Link from product

- Landing footer / help links → `https://docs.horyco.com`
- Admin in-app help (when wired) → same URL

## Repo structure

```
horyco-user-guide/
├── docs.json          # Navigation, theme, SEO, redirects
├── index.mdx          # Home — role-based entry
├── changelog.mdx      # What's new tab
├── getting-started/   # Onboarding
├── admin/             # Back office
├── pos/               # Floor / tablet
├── hardware/          # Equipment
├── playbooks/         # Venue-specific setup guides
├── help/              # FAQ, troubleshooting, support
├── logo/              # Light/dark navbar logos
├── images/            # OG image + future screenshots
└── favicon.svg
```

## Contributing

1. Edit English `.mdx` in plain language; ground claims in the current product code.
2. Run `npm run i18n:missing`, `npm run i18n:check`, and `npm run check` before opening a PR.
3. Update [changelog.mdx](changelog.mdx) for user-visible doc or product changes.
4. Product gaps still open → note in `_issues-found.md` and [known-limitations.mdx](help/known-limitations.mdx).

## Status

**v5 i18n (2026-06-08)** — 52 pages × 4 locales (`en`, `ru`, `uz`, `tr`); automated translation pipeline + CI i18n gate.
