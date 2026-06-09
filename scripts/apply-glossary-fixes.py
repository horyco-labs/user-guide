#!/usr/bin/env python3
"""Apply forbidden-term fixes from glossary.json across locale MDX files."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from i18n_utils import LOCALES, ROOT, apply_glossary, load_glossary

REGEX_FIXES: dict[str, list[tuple[str, str]]] = {
    "ru": [
        (r"\*\*Заряд\*\*", "**Оплатить**"),
        (r"\*\*Зарядка\*\*", "**Оплата**"),
        (r"Зарядите", "Оплатите"),
        (r"Заряд активируется", "Оплата активируется"),
        (r"первой \*\*Зарядкой\*\*", "первой **Оплатой**"),
        (r"— \*\*Заряд\*\* заблокирован", "— **Оплата** заблокирована"),
        (r"«Заряд выделен серым", "«Оплата неактивна"),
    ],
    "uz": [
        (r"\*\*Zarj\*\*", "**To'lash**"),
        (r"Zarjlash", "To'lash"),
        (r"Zarj qilish", "To'lash"),
        (r"yong'in kurslar", "taomlarni oshxonaga yuborish"),
        (r"yong'in;", "yuborish;"),
        (r"yong'in uchun", "yuborish uchun"),
    ],
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lang", nargs="+", default=list(LOCALES))
    args = parser.parse_args()

    glossary = load_glossary()
    forbidden = glossary.get("forbidden", {})
    if not forbidden:
        print("No forbidden terms in glossary")

    for lang in args.lang:
        lang_dir = ROOT / lang
        if not lang_dir.exists():
            continue
        fixed = 0
        for path in sorted(lang_dir.rglob("*.mdx")):
            text = path.read_text(encoding="utf-8")
            new = apply_glossary(text, lang)
            for bad, fix in forbidden.items():
                replacement = fix.get("all") or fix.get(lang)
                if replacement:
                    new = new.replace(bad, replacement)
            for pattern, repl in REGEX_FIXES.get(lang, []):
                new = re.sub(pattern, repl, new)
            if new != text:
                path.write_text(new, encoding="utf-8")
                fixed += 1
                print(f"fixed {path.relative_to(ROOT)}")
        print(f"[{lang}] {fixed} files updated")


if __name__ == "__main__":
    main()
