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
| DOC-ADM-005 | `uzbek_national` added to admin business type selector |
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
