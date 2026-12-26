#!/usr/bin/env python3
"""Valida destinos locais e fragmentos em links Markdown do projeto. Sem dependências."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")


def slugify(heading: str) -> str:
    heading = re.sub(r"[`*_~]", "", heading).strip().lower()
    heading = re.sub(r"[^\w\- ]", "", heading, flags=re.UNICODE)
    return re.sub(r"[\s]+", "-", heading)


def heading_slugs(path: Path) -> set[str]:
    slugs: set[str] = set()
    counts: dict[str, int] = {}
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError):
        return slugs
    for line in lines:
        match = HEADING_RE.match(line)
        if not match:
            continue
        base = slugify(match.group(1))
        count = counts.get(base, 0)
        counts[base] = count + 1
        slugs.add(base if count == 0 else f"{base}-{count}")
    return slugs


def main() -> int:
    markdown_files = sorted(ROOT.rglob("*.md"))
    errors: list[str] = []
    checked = 0
    for source in markdown_files:
        try:
            text = source.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{source.relative_to(ROOT)}: não foi possível ler: {exc}")
            continue
        for match in LINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            path_part, separator, fragment = target.partition("#")
            if not path_part:
                destination = source
            else:
                destination = (source.parent / path_part).resolve()
            try:
                destination.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{source.relative_to(ROOT)}: destino fora da pasta do projeto: {target}")
                continue
            checked += 1
            if not destination.exists():
                errors.append(f"{source.relative_to(ROOT)}: destino inexistente: {target}")
                continue
            if separator and fragment and destination.is_file() and destination.suffix.lower() == ".md":
                if fragment not in heading_slugs(destination):
                    errors.append(f"{source.relative_to(ROOT)}: fragmento inexistente: {target}")
    if errors:
        print("FALHA: links locais inválidos encontrados:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"OK: {checked} links locais verificados em {len(markdown_files)} arquivos Markdown; nenhum destino quebrado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
