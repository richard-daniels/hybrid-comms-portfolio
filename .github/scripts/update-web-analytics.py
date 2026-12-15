#!/usr/bin/env python3
"""Render aggregated Cloudflare RUM metrics as a public SVG (never visitor-level data)."""
import datetime as dt
import html
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen

QUERY = """
query ($account: String!, $site: String!, $start: Date!, $end: Date!) {
 viewer {
  accounts(filter: {accountTag: $account}) {
   daily: rumPageloadEventsAdaptiveGroups(
    limit: 8, filter: {siteTag: $site, requestHost: "richard-daniels.github.io",
                     date_geq: $start, date_leq: $end}, orderBy: [date_ASC]
   ) { count sum { visits } dimensions { date } }
   countries: rumPageloadEventsAdaptiveGroups(
    limit: 100, filter: {siteTag: $site, requestHost: "richard-daniels.github.io",
                        date_geq: $start, date_leq: $end}, orderBy: [count_DESC]
   ) { dimensions { countryName } count }
   referrers: rumPageloadEventsAdaptiveGroups(
    limit: 30, filter: {siteTag: $site, requestHost: "richard-daniels.github.io",
                       date_geq: $start, date_leq: $end}, orderBy: [count_DESC]
   ) { dimensions { refererHost } count }
  }
 }
}
"""

def svg(views, visits, countries, referrer, stamp):
    items = [("PAGE VIEWS", f"{views:,}"), ("VISITS", f"{visits:,}"),
             ("COUNTRIES", str(countries)), ("TOP REFERRER", referrer)]
    blocks = []
    for i, (label, value) in enumerate(items):
        x = 28 + (i % 2) * 436
        y = 108 + (i // 2) * 108
        value = value[:22] + "…" if len(value) > 23 else value
        blocks.append(
            f'<rect x="{x}" y="{y}" width="408" height="92" rx="12" fill="#142942" stroke="#2b4a67"/>'
            f'<text x="{x+20}" y="{y+29}" fill="#acbed2" font-size="15" font-family="Arial">{html.escape(label)}</text>'
            f'<text x="{x+20}" y="{y+68}" fill="#f5f8ff" font-size="30" font-weight="bold" font-family="Arial">'
            f'{html.escape(value)}</text>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="353" viewBox="0 0 900 353">'
        '<rect width="900" height="353" rx="18" fill="#09182a"/>'
        '<text x="28" y="45" fill="#f5f8ff" font-size="27" font-weight="bold" font-family="Arial">'
        'Engineering Portfolio · Web Analytics</text>'
        '<text x="28" y="75" fill="#e3bc66" font-size="16" font-family="Arial">'
        'Previous seven completed UTC days · Cloudflare</text>'
        + "".join(blocks) +
        f'<text x="28" y="344" fill="#afc0d6" font-size="13" font-family="Arial">'
        f'Updated {html.escape(stamp)} UTC · Visits are not unique people; countries approximate.</text></svg>\n'
    )

def main():
    today = dt.datetime.now(dt.timezone.utc).date()
    end = today - dt.timedelta(days=1)
    start = end - dt.timedelta(days=6)
    payload = {"query": QUERY, "variables": {
        "account": os.environ["CLOUDFLARE_ACCOUNT_ID"],
        "site": os.environ["CLOUDFLARE_SITE_TAG"],
        "start": start.isoformat(), "end": end.isoformat()
    }}
    req = Request(
        "https://api.cloudflare.com/client/v4/graphql",
        data=json.dumps(payload).encode(),
        headers={"Authorization": "Bearer " + os.environ["CLOUDFLARE_API_TOKEN"],
                 "Content-Type": "application/json"}, method="POST"
    )
    with urlopen(req, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError("Cloudflare GraphQL query failed; verify token permissions and site settings")
    accounts = (result.get("data") or {}).get("viewer", {}).get("accounts", [])
    if not accounts:
        raise RuntimeError("Cloudflare analytics account unavailable")
    account = accounts[0]
    daily = account.get("daily")
    if daily is None:
        raise RuntimeError("Cloudflare daily dataset unavailable")
    views = sum(int(x.get("count") or 0) for x in daily)
    visits = sum(int((x.get("sum") or {}).get("visits") or 0) for x in daily)
    countries = {
        (x.get("dimensions") or {}).get("countryName")
        for x in (account.get("countries") or [])
    } - {None, "", "Unknown"}
    referrer = next(
        ((x.get("dimensions") or {}).get("refererHost")
         for x in (account.get("referrers") or [])
         if (x.get("dimensions") or {}).get("refererHost") not in
         (None, "", "richard-daniels.github.io")),
        "Direct / none"
    )
    output = Path("docs/assets/web-analytics-status.svg")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(svg(views, visits, len(countries), referrer, today.isoformat()),
                      encoding="utf-8")
    print(f"Updated aggregate analytics for {start}–{end}: {views} page views, {visits} visits")

if __name__ == "__main__":
    main()
