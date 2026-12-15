#!/usr/bin/env python3
"""Merge Russian fragments without modifying any other language."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "apps/macos/Obelisk/Resources/Localizable.xcstrings"
FRAGMENTS = ROOT / "localization/ru"
PLACEHOLDER = re.compile(r"%(?:(\d+)\$)?([-+0 #]*\d*(?:\.\d+)?(?:ll|l)?[@diufgs])")

def signature(value):
    return sorted((int(pos or i), kind) for i, (pos, kind) in
                  enumerate(PLACEHOLDER.findall(value.replace("%%", "")), 1))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result

def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check catalog without writing")
    args = parser.parse_args()
    catalog = load(CATALOG)
    entries = catalog["strings"]
    translations = {}
    for path in sorted(FRAGMENTS.glob("*.json")):
        for key, value in load(path).items():
            require(key not in translations, f"Duplicate fragment key: {key}")
            translations[key] = value
    require(entries.keys() == translations.keys(),
            f"Missing: {sorted(entries.keys() - translations.keys())}; unknown: {sorted(translations.keys() - entries.keys())}")
    for key, value in translations.items():
        en = entries[key]["localizations"]["en"]
        require(("stringUnit" in en) == ("stringUnit" in value), f"Shape mismatch: {key}")
        if "stringUnit" in en:
            source = en["stringUnit"]["value"]
            units = [value["stringUnit"]]
        else:
            source = en["variations"]["plural"]["other"]["stringUnit"]["value"]
            forms = value["variations"]["plural"]
            require(set(forms) == {"one", "few", "many", "other"}, f"Plural mismatch: {key}")
            units = [form["stringUnit"] for form in forms.values()]
        for unit in units:
            require(unit["state"] == "translated" and bool(unit["value"]), f"Unfinished: {key}")
            require(signature(source) == signature(unit["value"]), f"Placeholder mismatch: {key}")
        if args.check:
            require(entries[key]["localizations"].get("ru") == value, f"Catalog differs: {key}")
        else:
            entries[key]["localizations"]["ru"] = value
    if not args.check:
        temporary = CATALOG.with_suffix(".tmp")
        temporary.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temporary.replace(CATALOG)
    print(f"Russian localization verified: {len(translations)} keys.")

if __name__ == "__main__":
    main()
