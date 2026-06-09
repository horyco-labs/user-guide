#!/usr/bin/env python3
"""Check translation completeness and glossary violations for ru/uz/tr locales."""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict

from i18n_utils import (
    LOCALES,
    ROOT,
    SKIP_FILES,
    find_violations,
    is_translated,
    list_en_mdx,
    section_of,
)


def check_locale(lang: str, en_files: list[str]) -> dict:
    missing: list[str] = []
    untranslated: list[str] = []
    violations: dict[str, list[str]] = {}
    by_section: dict[str, dict[str, int]] = defaultdict(
        lambda: {"ok": 0, "missing": 0, "untranslated": 0, "violations": 0}
    )

    for rel in en_files:
        sec = section_of(rel)
        dest = ROOT / lang / rel
        if not dest.exists():
            missing.append(rel)
            by_section[sec]["missing"] += 1
            continue
        content = dest.read_text(encoding="utf-8")
        if rel.split("/")[-1] in SKIP_FILES:
            by_section[sec]["ok"] += 1
            v = find_violations(content, lang)
            if v:
                violations[rel] = v
                by_section[sec]["violations"] += 1
            continue
        if not is_translated(content, lang):
            untranslated.append(rel)
            by_section[sec]["untranslated"] += 1
        else:
            by_section[sec]["ok"] += 1
        v = find_violations(content, lang)
        if v:
            violations[rel] = v
            by_section[sec]["violations"] += len(v)

    total = len(en_files)
    ok = total - len(missing) - len(untranslated)
    return {
        "lang": lang,
        "total": total,
        "ok": ok,
        "missing": missing,
        "untranslated": untranslated,
        "violations": violations,
        "by_section": dict(by_section),
        "pct": round(100 * ok / total, 1) if total else 0,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--lang", action="append", dest="langs")
    parser.add_argument("--fail-under", type=float, default=100.0)
    args = parser.parse_args()

    en_files = list_en_mdx()
    langs = args.langs or list(LOCALES)
    results = [check_locale(lang, en_files) for lang in langs if lang in LOCALES]

    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for r in results:
            print(f"\n== {r['lang'].upper()} == {r['pct']}% complete ({r['ok']}/{r['total']})")
            if r["missing"]:
                print(f"  Missing ({len(r['missing'])}): {', '.join(r['missing'][:5])}...")
            if r["untranslated"]:
                print(f"  Untranslated ({len(r['untranslated'])}): {', '.join(r['untranslated'][:8])}...")
            if r["violations"]:
                print(f"  Glossary violations ({len(r['violations'])} files)")
            for sec, counts in sorted(r["by_section"].items()):
                print(f"    {sec}: ok={counts['ok']} untranslated={counts['untranslated']} missing={counts['missing']}")

    failed = any(r["pct"] < args.fail_under for r in results)
    failed = failed or any(r["violations"] for r in results)
    failed = failed or any(r["missing"] or r["untranslated"] for r in results)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
