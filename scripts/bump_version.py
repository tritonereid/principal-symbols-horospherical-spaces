#!/usr/bin/env python3
"""Start a new manuscript version and preserve earlier files."""

import argparse
from pathlib import Path
import re


def prepare_updates(root, part):
    current = (root / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", current):
        raise ValueError("VERSION must contain a version such as 1.0.1")
    numbers = list(map(int, current.split(".")))
    index = ("major", "minor", "patch").index(part)
    numbers[index] += 1
    numbers[index + 1:] = [0] * (2 - index)
    updated = ".".join(map(str, numbers))

    name = f"principal-symbols-horospherical-spaces-v{current}"
    new_name = name.replace(current, updated)
    source = f"source/{name}.tex"
    new_source = f"source/{new_name}.tex"
    if (root / new_source).exists() or (root / f"{new_name}.pdf").exists():
        raise ValueError(f"Files for v{updated} already exist. No files changed.")

    texts = {}
    for file, marker, count in (
        ("CITATION.cff", f'version: "{current}"', 2),
        ("CITATION.bib", f"Version {current}.", 1),
        ("README.md", f"**Version:** {current} · ", 1),
        ("README.md", f"({name}.pdf)", 1),
        ("README.md", f"/releases/download/v{current}/{name}.pdf)", 1),
        ("README.md", f"({source})", 1),
        (source, f"pdfkeywords={{{name}}}", 1),
    ):
        if file not in texts:
            texts[file] = (root / file).read_text(encoding="utf-8")
        if texts[file].count(marker) != count:
            raise ValueError(f"{file} does not match VERSION. No files changed.")
        texts[file] = texts[file].replace(marker, marker.replace(current, updated))
    texts[new_source] = texts.pop(source)
    texts["VERSION"] = updated + "\n"
    return current, updated, texts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--part", choices=("major", "minor", "patch"), default="patch")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    try:
        current, updated, texts = prepare_updates(root, args.part)
    except (ValueError, FileNotFoundError) as exc:
        parser.error(str(exc))
    if args.dry_run:
        print(f"Would prepare manuscript: {current} -> {updated}")
        return
    for name, text in texts.items():
        (root / name).write_text(text, encoding="utf-8")
    print(f"Prepared manuscript: {current} -> {updated}")
    print(f"Edit source/principal-symbols-horospherical-spaces-v{updated}.tex")


if __name__ == "__main__":
    main()
