#!/usr/bin/env python3
"""Build inventory-report.html from the template by inlining SheetJS and the sample CSV.

Run: python3 build.py
Produces: inventory-report.html (single self-contained file).
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
TEMPLATE = ROOT / "inventory-report.template.html"
LIB = ROOT / "vendor" / "xlsx.full.min.js"
SAMPLE = ROOT / "sample-data.csv"
OUT = ROOT / "inventory-report.html"

def main():
    html = TEMPLATE.read_text(encoding="utf-8")
    lib = LIB.read_text(encoding="utf-8")
    sample = SAMPLE.read_text(encoding="utf-8")

    if "</script" in lib.lower():
        raise SystemExit("SheetJS contains </script — unsafe to inline.")
    if "</script" in sample.lower():
        raise SystemExit("Sample CSV contains </script — unsafe to inline.")

    html = html.replace("/*__SHEETJS__*/", lib)
    html = html.replace("/*__SAMPLE_CSV__*/", sample)

    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes)")

if __name__ == "__main__":
    main()
