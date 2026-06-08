# Horyco User Guide (public, Mintlify-ready)

End-user / staff–facing help for Horyco: the **Admin dashboard** (back office) and the **POS app** (tablet). Task-oriented, plain-language, non-technical.

- **Format:** Mintlify-ready `.mdx` pages + `docs.json` navigation. (Run `mintlify dev` once a Mintlify project is initialized here; content is authored text-first.)
- **What it documents:** the system as fixed on the `fix/launch-readiness-batch1` feature branches (api/pos/admin/landing) — the launch-target state, not the pre-fix audit state. Deferred features (real Soliq/OFD fiscal submission pending credentials, table reservations, multi-station kitchen routing) are marked "coming soon," never described as working.
- **Grounded in code:** every page was authored by reading the current code for that feature and then accuracy-verified against it. Source-of-truth for what's fixed vs still open: `horyco-docs/docs/launch-readiness/assessment/03-fix-log.md` and the go-live steps in `04-go-live-runbook.md`.
- **Structure:** Getting Started · Admin panel · POS app · Hardware & configurations · Restaurateur playbooks (café vs full-service) · Help/Troubleshooting.

> Status: **v1 complete (2026-06-08).** 33 section pages + `index.mdx` + `docs.json` nav (6 groups). All internal cross-links resolved.
>
> ⚠️ **This directory was once deleted by an external cleanup and restored from agent transcripts.** It is now its own git repo (`git log` here) as a recovery point — please commit changes and push it to a remote so it can't be lost again.
