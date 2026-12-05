"""
Quick helper to swap the portfolio placeholder URL once your portfolio website is deployed.

Usage:
    python scripts/update_portfolio_url.py https://your-live-domain.com
"""

from __future__ import annotations

import sys
from pathlib import Path

PLACEHOLDER = "https://YOUR-PORTFOLIO-DOMAIN.com"
ROOT = Path(__file__).resolve().parent.parent
TARGETS = [ROOT / "README.md"]


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].startswith(("http://", "https://")):
        print("Usage: python scripts/update_portfolio_url.py https://your-live-domain.com")
        sys.exit(1)

    new_url = sys.argv[1].rstrip("/")
    total_replacements = 0

    for path in TARGETS:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        count = text.count(PLACEHOLDER)
        if count > 0:
            path.write_text(text.replace(PLACEHOLDER, new_url), encoding="utf-8")
            total_replacements += count
            print(f"Updated {count} occurrence(s) in {path.name} -> {new_url}")

    if total_replacements == 0:
        print(f"No occurrences of {PLACEHOLDER} found.")
    else:
        print("Done! Review changes with `git diff` and commit.")


if __name__ == "__main__":
    main()
