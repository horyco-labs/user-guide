# Images & screenshots

Assets for the Horyco Help site. Mintlify serves files from this directory at `/images/...`.

## Current assets

| File | Used for |
| --- | --- |
| `og.png` | Open Graph / Twitter card (`docs.json` → `seo.metatags`) |

## Screenshot pipeline (Square / Toast style)

Capture from **staging or production** with a clean tenant (no real customer PII). Export as WebP or PNG, max width 1600px.

### Priority 1 — onboarding & first sale

| Filename | Screen | Page |
| --- | --- | --- |
| `onboarding-wizard.png` | Registration / business type step | [Create account](/getting-started/create-account) |
| `admin-integrations.png` | Settings → Integrations (Payme/Click) | [Create account](/getting-started/create-account) |
| `pos-home-order.png` | POS Home with cart + menu | [Taking orders](/pos/taking-orders) |
| `pos-payment.png` | Payment sheet (cash/card) | [Payments](/pos/payments) |

### Priority 2 — daily operations

| Filename | Screen | Page |
| --- | --- | --- |
| `pos-orders-board.png` | Orders tab — Ready / Paid | [Orders & receipts](/pos/orders-and-receipts) |
| `pos-kitchen-kds.png` | Kitchen board with tickets | [Kitchen & tickets](/pos/kitchen-kds) |
| `admin-menu-builder.png` | Menu categories + product | [Menu & catalog](/admin/menu) |
| `admin-dashboard.png` | Dashboard KPIs + chart | [Dashboard](/admin/dashboard) |

### Priority 3 — setup & hardware

| Filename | Screen | Page |
| --- | --- | --- |
| `pos-printer-settings.png` | Terminal settings → Printers | [Printers](/hardware/printers) |
| `admin-floor-plan.png` | Branches → table layout | [Branches](/admin/branches) |
| `admin-staff-roles.png` | Staff list + role column | [Staff](/admin/staff) |

## Usage in MDX

```mdx
<Frame>
  <img src="/images/pos-home-order.png" alt="POS Home screen with menu grid and order panel" />
</Frame>
```

Always include descriptive `alt` text. Prefer `<Frame>` for screenshots with optional caption.

## Naming rules

- Lowercase, hyphen-separated: `pos-kitchen-kds.png`
- Prefix by app: `admin-`, `pos-`, `onboarding-`
- No locale in filename (add `-ru` suffix only if we ship localized screenshots later)
