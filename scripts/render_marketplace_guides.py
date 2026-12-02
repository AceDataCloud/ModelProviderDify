"""Render the separate GitHub walkthrough for the signed 0.0.4 Marketplace release."""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDES = (
    (
        "docs/marketplace-guide.en.md",
        ".github/README.md",
        "marketplace-guide.zh-Hans.md",
        "README_zh_Hans.md",
    ),
    (
        "docs/marketplace-guide.zh-Hans.md",
        ".github/README_zh_Hans.md",
        "marketplace-guide.en.md",
        "README.md",
    ),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for source, output, source_link, output_link in GUIDES:
        text = (ROOT / source).read_text().replace(f"]({source_link})", f"]({output_link})")
        header = f"<!-- Generated from {source} by scripts/render_marketplace_guides.py. -->\n\n"
        target = ROOT / output
        if args.check:
            if not target.is_file() or target.read_text() != header + text:
                parser.exit(1, f"Outdated Marketplace walkthrough: {target}\n")
        else:
            target.write_text(header + text)


if __name__ == "__main__":
    main()
