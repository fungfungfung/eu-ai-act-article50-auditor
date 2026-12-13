"""Standalone local CLI for EU AI Act Article 50 Website Compliance Auditor.

Allows running audits locally against live URLs or saved HTML files without
requiring the Apify runtime.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .auditor import audit_html, discover_policy_links, normalize_url


def _fetch_sync(url: str, timeout: int = 15) -> tuple[int, str, str]:
    import requests

    resp = requests.get(
        url,
        timeout=timeout,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; EU-AI-Act-Article50-Auditor/1.0)"
        },
        allow_redirects=True,
    )
    return resp.status_code, resp.url, resp.text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit a website or local HTML file for EU AI Act Article 50 transparency compliance."
    )
    parser.add_argument("target", help="Website URL (https://...) or path to a local HTML file.")
    parser.add_argument(
        "--full",
        action="store_true",
        help="Include full raw evidence details instead of compact MCP JSON output.",
    )
    parser.add_argument(
        "--no-policy",
        action="store_true",
        help="Skip fetching linked Privacy Policy / AI Disclosure pages.",
    )
    args = parser.parse_args(argv)

    local_path = Path(args.target)
    if local_path.is_file():
        html = local_path.read_text(encoding="utf-8", errors="replace")
        report = audit_html(
            url=f"file://{local_path.resolve()}",
            html=html,
            http_status=200,
            policy_pages=[],
            compact_output=not args.full,
        )
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0

    url = normalize_url(args.target)
    status_code, final_url, html = _fetch_sync(url)
    policy_pages: list[dict[str, str]] = []
    if not args.no_policy:
        for p_url in discover_policy_links(final_url, html, max_links=2):
            try:
                p_status, p_final, p_html = _fetch_sync(p_url)
                if 200 <= p_status < 400:
                    policy_pages.append({"url": p_final, "html": p_html})
            except Exception:
                continue

    report = audit_html(
        url=final_url,
        html=html,
        http_status=status_code,
        policy_pages=policy_pages,
        compact_output=not args.full,
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
