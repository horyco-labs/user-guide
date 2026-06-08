# User Guide Documentation — Progress

**Completed:** 2026-06-08 (single end-to-end pass)  
**Content restructure:** 2026-06-08 (v3) — merge duplicates, job-based pages, honesty upfront  
**Scope:** ~50 MDX pages + `docs.json` — text-first, no images.

## v3 content principles

1. **One canonical page per topic** — refunds troubleshooting, onboarding pitfalls, KDS setup, cash drawer, multi-device sync merged into parent pages
2. **Train the rule, not the menu** — e.g. reprint → Check history; refund → Orders → Paid
3. **Known limitations in Start here** — owners see what's not live before buying hardware
4. **Playbooks index = go-live checklist** — not a separate orphan page
5. **Fewer files, same coverage** — 11 pages deleted after content absorbed

## Deleted (content merged elsewhere)

| Was | Now lives in |
| --- | --- |
| `choose-your-path`, `day-one-checklist` | `index.mdx`, `playbooks/index#go-live-checklist` |
| `onboarding-faq` | `create-account#common-onboarding-pitfalls` |
| `refunds-troubleshooting` | `troubleshooting#refunds-and-voids` |
| `orders-board`, `check-history` | `pos/orders-and-receipts` |
| `kitchen-display`, `cash-drawer`, `platform-install-guides`, `barcode-scanner`, `multiple-devices` | `kitchen-kds`, `printers`, `pos-setup`, `known-limitations`, `offline` |

## Sidebar (~32 pages)

Start here · Admin (11) · POS (7) · Equipment (2) · Venue guides · Help (3)

Hidden deep-dives (linked, not sidebar): admin-basics, profile-account, analytics-views, roles-permissions, settings-terminal, receipts-fiscal, refunds-voids, allergens, recommended-equipment, network-checklist, individual playbooks

## Product issues

See `_issues-found.md` for code fixes still open.
