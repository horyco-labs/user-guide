#!/usr/bin/env python3
"""Translate only locale files that fail i18n-check."""
from __future__ import annotations

import argparse
import importlib.util
import sys
from pathlib import Path

from i18n_utils import LOCALES, ROOT, is_translated, list_en_mdx

spec = importlib.util.spec_from_file_location(
    "batch", Path(__file__).parent / "batch-translate.py"
)
batch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(batch)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--lang", nargs="+", default=list(LOCALES))
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    en_files = list_en_mdx()
    for lang in args.lang:
        if lang not in LOCALES:
            continue
        for rel in en_files:
            if Path(rel).name in batch.SKIP_FILES:
                continue
            dest = ROOT / lang / rel
            src = ROOT / rel
            if args.force or not dest.exists() or not is_translated(
                dest.read_text(encoding="utf-8"), lang
            ):
                print(f"translate [{lang}] {rel}")
                dest.parent.mkdir(parents=True, exist_ok=True)
                batch.translate_file(src, dest, lang)


if __name__ == "__main__":
    main()
