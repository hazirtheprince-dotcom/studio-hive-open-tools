#!/usr/bin/env python3
"""MCP KiCad Inspector & DFM Validator Pro — Zero-Dependency JSON / OpenAPI Validator CLI (MIT).
Interactive Browser Tool: https://hive-studio-en.pages.dev/mcp-kicad-inspector-dfm-validator-pro/outil-gratuit.html
Full Kit & Docs: https://hive-studio-en.pages.dev/mcp-kicad-inspector-dfm-validator-pro/
"""
import argparse, json, pathlib, sys

def audit_spec(path: pathlib.Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    keys = list(data.keys()) if isinstance(data, dict) else []
    is_openapi = isinstance(data, dict) and ("openapi" in data or "swagger" in data) and "paths" in data
    paths_count = len(data.get("paths") or {}) if isinstance(data, dict) else 0
    return {"file": str(path), "valid_json": True, "is_openapi": is_openapi, "paths_count": paths_count, "top_keys": keys[:12]}

def main() -> None:
    p = argparse.ArgumentParser(description="MCP KiCad Inspector & DFM Validator Pro")
    p.add_argument("file", nargs="?", help="Path to JSON / OpenAPI / package.json file to validate")
    args = p.parse_args()
    if args.file:
        print(json.dumps(audit_spec(pathlib.Path(args.file)), indent=2))
        return
    print(json.dumps({"tool": "MCP KiCad Inspector & DFM Validator Pro", "interactive_url": "https://hive-studio-en.pages.dev/mcp-kicad-inspector-dfm-validator-pro/outil-gratuit.html", "full_pack": "https://hive-studio-en.pages.dev/mcp-kicad-inspector-dfm-validator-pro/"}, indent=2))

if __name__ == "__main__":
    main()
