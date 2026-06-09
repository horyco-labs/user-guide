# Issues Found During User Guide Documentation

**Last updated:** 2026-06-08 after fix pass.

## Fixed in code

| ID | Fix |
|----|-----|
| DOC-POS-001 | **Kitchen** nav tab added → opens `/kitchen` |
| DOC-POS-002 | `SessionStatusWidget` mounted in nav for payment/finance roles |
| DOC-POS-003 | `SessionClosedBanner` wired on POS shell |
| DOC-POS-004 | **Charge** action restored for `partiallyPaid` orders |
| DOC-POS-006 | Opening float quick chips show plain numbers (no hardcoded `$`) |
| DOC-POS-009 | Check history never had refund UI — docs route refunds via Orders → Paid |
| DOC-POS-010 | Cash drawer kick already wired via `maybeKickCashDrawerForPayment` (needs `cashDrawerEnabled` branch setting) |
| DOC-POS-012 | Fiscal button hidden when fiscal is disabled |
| DOC-POS-013 | `duplicateCharge` removed from void-item reason list |
| DOC-POS-014 | Payment disabled tooltips localized (EN/RU/UZ) |
| DOC-ADM-001 | Categories, Customers, Branches analytics added to sidebar nav |
| DOC-ADM-002 | Docs reconciled (analytics vs views) |
| DOC-ADM-005 | Docs reconciled: `uzbek_national` API-supported but **not** in admin onboarding selector yet |
| Mintlify | `pos/refunds-voids.mdx` duplicate `</Accordion>` tags removed |

## Still open (documented in [known-limitations](/help/known-limitations))

| ID | Issue |
|----|-------|
| DOC-POS-005 | Cancel order — no POS UI (admin Orders only) |
| DOC-POS-007 | Session actions still long-press shift chip (affordance) |
| DOC-POS-008 | Search hidden on viewport &lt; 1100px |
| DOC-POS-011 | Digital KDS contract/sync gaps |
| DOC-ADM-003 | Onboarding payment persistence — verify backend per tenant |
| DOC-ADM-004 | Staff invite email/SMS not automated |
| DOC-ADM-006 | Customer status change UI missing on detail |
| DOC-ADM-007 | Some Settings tax/service pages may be stubs |
| DOC-ADM-008 | Uzum not in integrations config |
| DOC-X-001 | Soliq/OFD fiscal submission not live |
| DOC-X-002 | Multi-station kitchen routing |
| DOC-X-003 | Barcode scanner not supported |
| DOC-X-004 | Offline PIN for new staff mid-outage |
| DOC-X-005 | WebSocket first-connect sync (FND-016) |
| DOC-X-006 | Table reservations UI |

## i18n — MT drafts only; deep audit required

**Policy (2026-06-08):** Batch Google Translate is **not trusted**. `i18n:check` uses strict body-language detection (English openers + stopwords). `i18n:audit` compares POS terms to `app_*.arb` and writes `scripts/i18n/audit-report.json`.

**Known risk:** MT can pass frontmatter while body stays English — always run `npm run i18n:check` after batch runs, then `npm run i18n:audit` before release.

| Locale | Automation | Human review priority | Status |
| --- | --- | --- | --- |
| **uz** | 52/52 MT + glossary | **Required:** getting-started, POS (12), help (4), admin core | Pending native speaker QA |
| **ru** | 52/52 MT + glossary sweep | **Required:** POS term alignment vs `app_ru.arb`; spot-check admin | Pending product QA |
| **tr** | 52/52 MT + glossary | **Required:** POS (12), admin (14), playbooks tone | Pending native speaker QA |
| **en** | Canonical | Spot-check after product changes | Current |

**Review matrix (post-MT):**

| Section | uz | ru | tr |
| --- | --- | --- | --- |
| getting-started | Required | Spot-check | Spot-check |
| POS (12) | Required | Required | Required |
| Admin (14) | Required | Spot-check | Required |
| playbooks (11) | High | Medium | Medium |
| hardware (4) | Low | Low | Low |
| help (4) | Required | Required | Required |

**Known MT limitations to watch in review:**

- Uzbek: occasional awkward phrasing around course firing / kitchen send
- Russian: formal **вы** preferred over informal **ты** in FAQ
- Turkish: English loanwords for fiscal terms (X/Z report) — acceptable if consistent
- All locales: `index.mdx` / `changelog.mdx` updated via MT — verify tone on home page

**Pipeline commands:** `npm run i18n:missing`, `npm run i18n:glossary`, `npm run i18n:check`
