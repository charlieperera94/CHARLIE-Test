# 3PL Inventory Report

A single self-contained HTML dashboard for visualizing standard 3PL inventory
dumps. You send your customer one file (`inventory-report.html`). They open it
in Chrome/Edge, drag their `.xlsx` or `.csv` inventory dump onto it, and get an
interactive multi-tab report — no install, no internet, no Excel pivot
rebuilding.

## What's in this repo

| File | Purpose |
| --- | --- |
| `inventory-report.html` | **The deliverable.** Send this file to your customer. |
| `inventory-report.template.html` | Source template (edit this, then rebuild). |
| `vendor/xlsx.full.min.js` | SheetJS, inlined into the deliverable at build time. |
| `sample-data.csv` | Synthetic dump for the "Load sample" button + demos. |
| `build.py` | Inlines the library + sample CSV into the template. |

## Expected columns

`Whse, Owner, ItemID, Description, UOM, UOM Desc, Group, Loc, Weight, PFP, PackID, LotID, Inv Creationdate, On Hand, Alloc, QtyAvl`

Header matching is case- and whitespace-insensitive; common variants like
`On Hand` / `OnHand` / `QOH` are accepted. The first sheet of an `.xlsx` is
read.

## Tabs

1. **Overview** — exception strip (negative qty, alloc > on-hand, loose
   lines, pallets split across locations), KPI tiles, on-hand composition,
   top-10 SKUs / locations / warehouses.
2. **By Warehouse** — per-warehouse rollup + network totals.
3. **SKU × Location** — pallet-count (or on-hand / available) pivot with
   heat shading, row and column totals.
4. **By Location** — one row per `Whse + Loc`, with mixed-SKU locations
   flagged.
5. **By Pallet** — one row per `PackID`, age in days from
   `Inv Creationdate`, CSV export.
6. **Raw Data** — every row, sortable / searchable, CSV export.

Top-bar global filters (Whse, Group, date range, free-text search) apply
across every tab.

## Customer instructions (paste in your email)

> 1. Save `inventory-report.html` to your desktop.
> 2. Double-click to open in Chrome or Edge.
> 3. Drag your inventory dump file (`.xlsx` or `.csv`) onto the page.
> 4. Click around the tabs. Use the filter bar at the top to slice by
>    warehouse, group, or date. Export filtered views as CSV.
>
> Nothing leaves your computer — the file is processed locally in your
> browser.

## Rebuilding the HTML

```
python3 build.py
```

This re-reads `inventory-report.template.html`, `vendor/xlsx.full.min.js`,
and `sample-data.csv` and writes the inlined `inventory-report.html`.
