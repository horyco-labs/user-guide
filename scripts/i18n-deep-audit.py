#!/usr/bin/env python3
"""
Deep translation quality audit — stricter than i18n-check.py.

Checks:
  1. English scaffold still present (openers + stopwords)
  2. Glossary forbidden patterns
  3. POS UI terms vs product app_*.arb (ru, uz only — no app_tr.arb)
  4. Title/body language mismatch

Exit 1 if any critical issue. Writes scripts/i18n/audit-report.json.

MT translations are machine_draft until a human marks reviewed in audit-report.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from i18n_utils import (
    LOCALES,
    ROOT,
    SKIP_FILES,
    UI_LABELS,
    english_opener_count,
    english_stopword_count,
    find_violations,
    is_translated,
    list_en_mdx,
    section_of,
    split_frontmatter,
)

REPO_ROOT = ROOT.parent
ARB_PATHS = {
    "ru": REPO_ROOT / "horyco-pos/lib/l10n/app_ru.arb",
    "uz": REPO_ROOT / "horyco-pos/lib/l10n/app_uz.arb",
}

# EN label in docs prose → arb key
POS_TERM_KEYS = {
    "Home": "posNavHome",
    "Tables": "posNavTables",
    "Orders": "posNavOrders",
    "Customers": "posNavCustomers",
    "Check history": "posNavCheckHistory",
    "Kitchen": "posNavKitchen",
    "Charge": "orderCharge",
}


def parse_arb(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    entries: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r'^\s*"([^"@][^"]*)"\s*:\s*"((?:\\.|[^"\\])*)"', line)
        if m:
            entries[m[1]] = m[2]
    return entries


def load_arb_terms(lang: str) -> dict[str, str]:
    arb = parse_arb(ARB_PATHS.get(lang, Path()))
    en_arb = parse_arb(REPO_ROOT / "horyco-pos/lib/l10n/app_en.arb")
    out: dict[str, str] = {}
    for en_label, key in POS_TERM_KEYS.items():
        val = arb.get(key) or UI_LABELS.get(lang, {}).get(en_label, "")
        val = re.sub(r"\{[^}]+\}", "", val).strip()
        if val:
            out[en_label] = val
        elif en_label in UI_LABELS.get(lang, {}):
            out[en_label] = UI_LABELS[lang][en_label]
    return out


def audit_file(rel: str, lang: str, arb_terms: dict[str, str]) -> list[dict]:
    path = ROOT / lang / rel
    issues: list[dict] = []
    if not path.exists():
        issues.append({"severity": "critical", "code": "missing_file", "detail": "locale file missing"})
        return issues

    content = path.read_text(encoding="utf-8")
    _, fm, body = split_frontmatter(content)

    if rel.split("/")[-1] not in SKIP_FILES:
        if not is_translated(content, lang):
            openers = [m for m in (
                "This page", "By the end", "Before any", "Not everyone", "Getting to the"
            ) if m in body]
            issues.append({
                "severity": "critical",
                "code": "english_body",
                "detail": f"Body still English or scaffold (openers={openers}, stopwords={english_stopword_count(body)})",
            })

    for v in find_violations(content, lang):
        issues.append({"severity": "major", "code": "glossary_violation", "detail": v})

    # Title still English while claiming locale
    if fm and re.search(r'title:\s*"[A-Z][a-z]+ [a-z]', fm):
        if lang in ("uz", "tr") and english_stopword_count(body) < 5:
            pass  # Turkish titles can look English
        elif lang == "uz" and not re.search(r"[oʻgʻʻ]|buyurtma|to'lov", fm, re.I):
            issues.append({"severity": "major", "code": "english_title", "detail": "Frontmatter title looks English"})

    if section_of(rel) == "pos" and lang in ARB_PATHS:
        for en_label, expected in arb_terms.items():
            # Wrong RU/UZ term if doc uses known bad MT but not product term in POS pages
            bad_ru = {"Зарядить", "Проверить историю", "Заряд"}
            if lang == "ru" and any(b in content for b in bad_ru):
                issues.append({
                    "severity": "major",
                    "code": "arb_mismatch",
                    "detail": f"Uses MT-corrupted Charge/Check term; product has «{expected}» for {en_label}",
                })
            if lang == "uz" and re.search(r"\bZarj\b", content):
                issues.append({
                    "severity": "major",
                    "code": "arb_mismatch",
                    "detail": f"Uses Zarj; product has «{expected}» for {en_label}",
                })

    return issues


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--lang", action="append")
    args = parser.parse_args()

    langs = args.lang or list(LOCALES)
    en_files = list_en_mdx()
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "policy": "machine_draft — requires human review before trusted",
        "locales": {},
    }
    critical_count = 0

    for lang in langs:
        arb_terms = load_arb_terms(lang) if lang in ("ru", "uz") else {}
        locale_report = {
            "files": {},
            "summary": {"critical": 0, "major": 0, "minor": 0, "machine_draft": 0},
        }
        for rel in en_files:
            issues = audit_file(rel, lang, arb_terms)
            if issues:
                locale_report["files"][rel] = issues
                for i in issues:
                    locale_report["summary"][i["severity"]] = (
                        locale_report["summary"].get(i["severity"], 0) + 1
                    )
                    if i["severity"] == "critical":
                        critical_count += 1
            else:
                locale_report["summary"]["machine_draft"] += 1

        report["locales"][lang] = locale_report

    out_path = ROOT / "scripts" / "i18n" / "audit-report.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        for lang, data in report["locales"].items():
            s = data["summary"]
            bad = len(data["files"])
            print(f"\n== {lang.upper()} deep audit == {bad} files with issues")
            print(f"   critical={s.get('critical',0)} major={s.get('major',0)} clean-ish={s.get('machine_draft',0)}")
            for rel, issues in list(data["files"].items())[:8]:
                codes = ", ".join(i["code"] for i in issues)
                print(f"   {rel}: {codes}")
            if bad > 8:
                print(f"   ... and {bad - 8} more (see audit-report.json)")

    print(f"\nWrote {out_path}")
    sys.exit(1 if critical_count else 0)


if __name__ == "__main__":
    main()
