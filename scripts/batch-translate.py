#!/usr/bin/env python3
"""Batch-translate English MDX to ru/uz/tr with glossary, term protection, and link prefixing."""
from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path

from deep_translator import GoogleTranslator

from i18n_utils import (
    LOCALES,
    ROOT,
    SKIP_FILES,
    UI_LABELS,
    apply_glossary,
    apply_ui_labels,
    is_translated,
    list_en_mdx,
    protect_special,
    split_frontmatter,
    unprotect_special,
)

CODE_FENCE = re.compile(r"^```[\s\S]*?^```", re.MULTILINE)
HREF = re.compile(r'href="([^"]+)"')
LINK = re.compile(r'\]\(([^)]+)\)')

LANG_TARGETS = {"ru": "ru", "uz": "uz", "tr": "tr"}


def prefix_links(content: str, lang: str) -> str:
    prefix = f"/{lang}"

    def fix_href(m: re.Match) -> str:
        url = m.group(1)
        if url.startswith(("http", "#", f"/{lang}/")):
            return m.group(0)
        if url.startswith("/"):
            return f'href="{prefix}{url}"'
        return m.group(0)

    def fix_md(m: re.Match) -> str:
        url = m.group(1)
        if url.startswith(("http", "#", f"/{lang}/")):
            return m.group(0)
        if url.startswith("/"):
            return f"]({prefix}{url})"
        return m.group(0)

    content = HREF.sub(fix_href, content)
    content = LINK.sub(fix_md, content)
    return content


def translate_text(text: str, lang: str, translator: GoogleTranslator) -> str:
    if not text.strip():
        return text
    protected, reps = protect_special(text)
    try:
        out = translator.translate(protected)
    except Exception as e:
        print(f"  warn: chunk failed ({e}), keeping English")
        return text
    if out is None:
        return text
    out = unprotect_special(out, reps)
    out = apply_ui_labels(out, lang)
    out = apply_glossary(out, lang)
    return out


def translate_frontmatter(fm: str, lang: str, translator: GoogleTranslator) -> str:
    lines = []
    for line in fm.splitlines():
        if line.startswith(("title:", "description:")):
            key, _, val = line.partition(":")
            val = val.strip().strip('"')
            if val:
                val = translate_text(val, lang, translator)
                lines.append(f'{key}: "{val}"')
            else:
                lines.append(line)
        else:
            lines.append(line)
    return "\n".join(lines)


def chunk_body(body: str) -> list[str]:
    parts: list[str] = []
    last = 0
    for m in CODE_FENCE.finditer(body):
        if m.start() > last:
            parts.append(body[last : m.start()])
        parts.append(m.group(0))
        last = m.end()
    if last < len(body):
        parts.append(body[last:])
    return parts


def translate_body(body: str, lang: str, translator: GoogleTranslator) -> str:
    chunks = chunk_body(body)
    out: list[str] = []
    component_markers = (
        "<Card",
        "<Step",
        "<Accordion",
        "<Warning",
        "<Note",
        "<Tip",
        "<CardGroup",
        "</Card",
        "</Step",
        "</Accordion",
        "</Warning",
        "</Note",
        "</Tip",
        "</CardGroup",
        "<AccordionGroup",
        "</AccordionGroup",
    )
    for chunk in chunks:
        if chunk.startswith("```"):
            out.append(chunk)
            continue
        paras = re.split(r"(\n\n+)", chunk)
        for para in paras:
            if re.match(r"^\n+$", para or ""):
                out.append(para)
                continue
            if not para.strip():
                out.append(para)
                continue
            lines = para.split("\n")
            buf: list[str] = []
            for line in lines:
                if line.strip().startswith("<") and any(x in line for x in component_markers):
                    if buf:
                        block = "\n".join(buf)
                        out.append(translate_text(block, lang, translator))
                        buf = []

                    def tr_title(m: re.Match) -> str:
                        inner = m.group(1)
                        return f'title="{translate_text(inner, lang, translator)}"'

                    if "title=" in line:
                        line = re.sub(r'title="([^"]+)"', tr_title, line)
                    out.append(line)
                else:
                    buf.append(line)
            if buf:
                block = "\n".join(buf)
                out.append(translate_text(block, lang, translator))
    result = "".join(out)
    return apply_glossary(apply_ui_labels(result, lang), lang)


def translate_file(src: Path, dest: Path, lang: str) -> None:
    content = src.read_text(encoding="utf-8")
    content = prefix_links(content, lang)
    target = LANG_TARGETS[lang]
    translator = GoogleTranslator(source="en", target=target)

    _, fm, body = split_frontmatter(content)
    if not fm and not body:
        dest.write_text(content, encoding="utf-8")
        return
    if fm:
        new_fm = translate_frontmatter(fm, lang, translator)
        new_body = translate_body(body, lang, translator)
        dest.write_text(f"---\n{new_fm}\n---\n{new_body}", encoding="utf-8")
    else:
        dest.write_text(translate_body(content, lang, translator), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Batch translate horyco-user-guide MDX")
    parser.add_argument("langs", nargs="*", default=list(LOCALES), help="Locales: ru uz tr")
    parser.add_argument("--force", action="store_true", help="Re-translate even if marked done")
    parser.add_argument("--file", action="append", dest="files", help="Only these relative paths")
    args = parser.parse_args()

    langs = [l for l in args.langs if l in LOCALES] or list(LOCALES)
    en_files = args.files or list_en_mdx()
    print(f"Translating {len(en_files)} files to {langs} (force={args.force})")

    for lang in langs:
        for rel in en_files:
            if Path(rel).name in SKIP_FILES:
                continue
            src = ROOT / rel
            dest = ROOT / lang / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.exists() and not args.force:
                if is_translated(dest.read_text(encoding="utf-8"), lang):
                    print(f"  [{lang}] {rel} (skip, translated)")
                    continue
            print(f"  [{lang}] {rel}")
            translate_file(src, dest, lang)
            time.sleep(0.15)
    print("Done.")


if __name__ == "__main__":
    main()
