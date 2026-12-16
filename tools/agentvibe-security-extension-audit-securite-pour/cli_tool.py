#!/usr/bin/env python3
"""AgentVibe Security - Extension d'Audit de Sécurité pour Workflows IA — Live HTTPS & Security Headers Auditor CLI (MIT).
Interactive Browser Tool: https://hive-studio-fr.pages.dev/agentvibe-security-extension-audit-securite-pour-wor/outil-gratuit.html
Full Kit & Docs: https://hive-studio-fr.pages.dev/agentvibe-security-extension-audit-securite-pour-wor/
"""
import argparse, json, urllib.request

REQUIRED_HEADERS = ["strict-transport-security", "content-security-policy", "x-content-type-options", "x-frame-options", "referrer-policy"]

def audit_url(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "StudioHIVE-CLI-Auditor/1.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        hdrs = {k.lower(): v for k, v in r.headers.items()}
        present = [h for h in REQUIRED_HEADERS if h in hdrs]
        missing = [h for h in REQUIRED_HEADERS if h not in hdrs]
        score = round(len(present) / len(REQUIRED_HEADERS) * 100)
        return {"url": url, "status": r.status, "https": url.startswith("https://"), "score_100": score, "present": present, "missing": missing}

def main() -> None:
    p = argparse.ArgumentParser(description="AgentVibe Security - Extension d'Audit de Sécurité pour Workflows IA")
    p.add_argument("--url", help="Target HTTPS URL to audit (e.g. https://example.com)")
    args = p.parse_args()
    if args.url:
        print(json.dumps(audit_url(args.url), indent=2))
        return
    print(json.dumps({"tool": "AgentVibe Security - Extension d'Audit de Sécurité pour Workflows IA", "interactive_url": "https://hive-studio-fr.pages.dev/agentvibe-security-extension-audit-securite-pour-wor/outil-gratuit.html", "full_pack": "https://hive-studio-fr.pages.dev/agentvibe-security-extension-audit-securite-pour-wor/"}, indent=2))

if __name__ == "__main__":
    main()
