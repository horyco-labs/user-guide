#!/usr/bin/env python3
"""Deprecated: use translate-missing.py instead."""
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    script = Path(__file__).parent / "translate-missing.py"
    args = ["python3", str(script)]
    if len(sys.argv) > 1:
        for lang in sys.argv[1:]:
            args.extend(["--lang", lang])
    raise SystemExit(subprocess.call(args))
