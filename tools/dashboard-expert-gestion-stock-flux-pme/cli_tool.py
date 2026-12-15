#!/usr/bin/env python3
"""Dashboard Expert Gestion Stock & Flux PME — Open-Source Zero-Dependency CLI Helper (MIT License).
Interactive Browser Tool: https://hive-studio-fr.pages.dev/dashboard-expert-gestion-stock-flux-pme/outil-gratuit.html
Complete Toolkit & Documentation: https://hive-studio-fr.pages.dev/dashboard-expert-gestion-stock-flux-pme/
"""
import argparse, json, re, sys

def check_be_vat(vat: str) -> dict:
    v = re.sub(r"[\s.\-]", "", vat.upper())
    m = re.match(r"^BE([01]\d{7})(\d{2})$", v)
    if not m:
        return {"input": v, "valid": False, "reason": "INVALID_FORMAT"}
    exp = 97 - (int(m.group(1)) % 97)
    return {"input": v, "valid": int(m.group(2)) == exp, "expected_check": f"{exp:02d}"}

def main() -> None:
    p = argparse.ArgumentParser(description="Dashboard Expert Gestion Stock & Flux PME")
    p.add_argument("--vat", help="Belgian VAT number (e.g. BE0403170701)")
    p.add_argument("--info", action="store_true", help="Print live interactive tool URL")
    args = p.parse_args()
    if args.vat:
        print(json.dumps(check_be_vat(args.vat), indent=2))
        return
    print(json.dumps({"tool": "Dashboard Expert Gestion Stock & Flux PME", "interactive_url": "https://hive-studio-fr.pages.dev/dashboard-expert-gestion-stock-flux-pme/outil-gratuit.html", "full_pack": "https://hive-studio-fr.pages.dev/dashboard-expert-gestion-stock-flux-pme/"}, indent=2))

if __name__ == "__main__":
    main()
