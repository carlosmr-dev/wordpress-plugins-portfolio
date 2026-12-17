"""Read-only inventory of published plugin files and gettext catalogs.

This verifies bytes and metadata; it does not parse or execute PHP and is not
a vulnerability scanner. No production data is loaded.
"""
from __future__ import annotations

import ast
import gettext
import hashlib
import json
import re
import zipfile
from pathlib import Path

PORTFOLIO = Path(__file__).resolve().parents[1]
ROOT = PORTFOLIO.parent
OUT = PORTFOLIO / "audits" / "2026-12-17"


def header(text, key):
    match = re.search(r"^\s*\*?\s*" + re.escape(key) + r":\s*(.+)$", text, re.M | re.I)
    return match.group(1).strip() if match else None


def po_catalog(path):
    result, entry, field = {}, {}, None
    def flush():
        if "msgid" in entry and entry["msgid"]:
            result[entry["msgid"]] = entry.get("msgstr", "")
    for raw in path.read_text(encoding="utf-8-sig").splitlines() + [""]:
        line = raw.strip()
        if not line:
            flush()
            entry, field = {}, None
        elif line.startswith("#"):
            continue
        elif line.startswith(("msgid ", "msgstr ")):
            field, value = line.split(" ", 1)
            entry[field] = ast.literal_eval(value)
        elif line.startswith('"') and field:
            entry[field] += ast.literal_eval(line)
        else:
            raise ValueError(f"Unsupported gettext syntax: {path.name}: {line}")
    return result


def main():
    plugins = json.loads((PORTFOLIO / "plugins.json").read_text(encoding="utf-8-sig"))
    inventory, function_owners = [], {}
    original_count, php_lines, utf8_files = 0, 0, 0
    for plugin in plugins:
        slug = plugin["slug"]
        repo = ROOT / "repos" / slug
        package = ROOT / "originals" / (slug + ".zip")
        with zipfile.ZipFile(package) as archive:
            names = [entry for entry in archive.infolist() if not entry.is_dir()]
            for entry in names:
                path = Path(entry.filename)
                if path.parts[0] != slug or ".." in path.parts:
                    raise ValueError("Invalid archive path")
                expected = archive.read(entry)
                actual = (ROOT / "repos" / path).read_bytes()
                if hashlib.sha256(expected).digest() != hashlib.sha256(actual).digest():
                    raise ValueError("Original changed: " + entry.filename)
            original_count += len(names)
        source_files = sorted(repo.glob("*.php"))
        main_path = next(path for path in source_files if "Plugin Name:" in path.read_text(encoding="utf-8-sig"))
        source = main_path.read_text(encoding="utf-8-sig")
        readme = (repo / "readme.txt").read_text(encoding="utf-8-sig")
        for path in source_files:
            contents = path.read_text(encoding="utf-8-sig")
            php_lines += len(contents.splitlines())
            for name in re.findall(r"\bfunction\s+(\w+)\s*\(", contents):
                function_owners.setdefault(name, []).append(slug + "/" + path.name)
        text_originals = []
        for entry in names:
            path = ROOT / "repos" / entry.filename
            if path.suffix.lower() in {".php", ".txt", ".po", ".pot"}:
                path.read_text(encoding="utf-8-sig", errors="strict")
                utf8_files += 1
                text_originals.append(str(path.relative_to(repo)))
        loads = re.findall(r"load_plugin_textdomain\(\s*['\"]([^'\"]+)", source)
        runtime_strings = []
        for match in re.finditer(r"\b(?:esc_html__|esc_attr__|__)\(\s*'([^']*)'\s*(?:,\s*'([^']*)')?\s*\)", source):
            runtime_strings.append({"text": match.group(1), "domain": match.group(2) or "default", "line": source[:match.start()].count("\n") + 1})
        catalogs = []
        for path in sorted(repo.glob("languages/*.mo")):
            with path.open("rb") as stream:
                translations = gettext.GNUTranslations(stream)
            actual_catalog = {key: value for key, value in translations._catalog.items() if key}
            po_path = path.with_suffix(".po")
            po = po_catalog(po_path) if po_path.exists() else {}
            catalogs.append({
                "file": str(path.relative_to(repo)),
                "language": translations.info().get("language"),
                "entries": len(actual_catalog),
                "po_matches_mo": po == actual_catalog,
                "uses_slug_filename": path.name.startswith(slug + "-"),
                "runtime_strings_missing": [item["text"] for item in runtime_strings if item["text"] not in actual_catalog],
            })
        inventory.append({
            "slug": slug,
            "main_file": main_path.name,
            "version": header(source, "Version"),
            "stable_tag": header(readme, "Stable tag"),
            "tested_up_to": header(readme, "Tested up to"),
            "requires_php": header(readme, "Requires PHP"),
            "text_domain": header(source, "Text Domain"),
            "loaded_domains": loads,
            "runtime_strings": runtime_strings,
            "catalogs": catalogs,
            "php_files": len(source_files),
            "original_files": len(names),
            "original_bytes_match": True,
            "zip_sha256": hashlib.sha256(package.read_bytes()).hexdigest(),
            "readme_tags": [x.strip() for x in (header(readme, "Tags") or "").split(",")],
            "functions": re.findall(r"\bfunction\s+(\w+)\s*\(", source),
            "text_files_read_utf8": text_originals,
        })
    result = {
        "date": "2026-12-17",
        "method": "Static inventory, gettext parsing and byte verification. No PHP execution.",
        "plugins": len(inventory),
        "original_files_verified": original_count,
        "php_files": sum(item["php_files"] for item in inventory),
        "php_lines": php_lines,
        "original_text_files_valid_utf8": utf8_files,
        "duplicate_function_names": {name: owners for name, owners in function_owners.items() if len(owners) > 1},
        "inventory": inventory,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "inventory.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in result.items() if key != "inventory"}, ensure_ascii=True))
    for item in inventory:
        print(json.dumps({key: item[key] for key in ("slug", "version", "stable_tag", "loaded_domains", "catalogs")}, ensure_ascii=True))


if __name__ == "__main__":
    main()
