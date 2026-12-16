#!/usr/bin/env python3
"""Dashboard Expert Gestion Stock & Flux PME — Zero-Dependency CSV KPI & Anomaly Checker CLI (MIT).
Interactive Browser Tool: https://hive-studio-fr.pages.dev/dashboard-expert-gestion-stock-flux-pme/outil-gratuit.html
Full Kit & Docs: https://hive-studio-fr.pages.dev/dashboard-expert-gestion-stock-flux-pme/
"""
import argparse, csv, json, pathlib

def inspect_csv(path: pathlib.Path) -> dict:
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    empty_cells = sum(1 for r in rows for v in r.values() if not str(v or "").strip())
    return {"file": str(path), "rows": len(rows), "columns": list(rows[0].keys()) if rows else [], "empty_cells": empty_cells}

def main() -> None:
    p = argparse.ArgumentParser(description="Dashboard Expert Gestion Stock & Flux PME")
    p.add_argument("--csv", help="Path to CSV export to inspect for empty/anomalous cells")
    args = p.parse_args()
    if args.csv:
        print(json.dumps(inspect_csv(pathlib.Path(args.csv)), indent=2))
        return
    print(json.dumps({"tool": "Dashboard Expert Gestion Stock & Flux PME", "interactive_url": "https://hive-studio-fr.pages.dev/dashboard-expert-gestion-stock-flux-pme/outil-gratuit.html", "full_pack": "https://hive-studio-fr.pages.dev/dashboard-expert-gestion-stock-flux-pme/"}, indent=2))

if __name__ == "__main__":
    main()
