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

## Validate before publishing

```bash
npm run check   # broken internal links
```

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

1. Edit `.mdx` in plain language; ground claims in the current product code.
2. Run `npm run check` before opening a PR.
3. Update [changelog.mdx](changelog.mdx) for user-visible doc or product changes.
4. Product gaps still open → note in `_issues-found.md` and [known-limitations.mdx](help/known-limitations.mdx).

## Status

**v3 (2026-06-08)** — ~50 pages, journey-based navigation, Horyco brand theme, contextual AI menu, public-deploy ready.
