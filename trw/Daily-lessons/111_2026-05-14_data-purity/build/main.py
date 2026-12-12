#!/usr/bin/env python3
"""
Data Purity tool for Polymarket research.

Three commands, all free, no API key:
  python main.py market <polymarket-slug>   -> the market's exact rules + which sources are PRIMARY
  python main.py github <owner/repo>        -> weekly commit counts (raw engineering activity)
  python main.py sec <TICKER>               -> latest official SEC filings (10-K, 10-Q, 8-K, Form 4)

Idea: your bot should read the thing that DECIDES the market (the resolution source)
and raw data (code, filings, ledgers) - not news articles about it.
"""
import os
import re
import sys
import time
from collections import Counter
from datetime import datetime, timedelta, timezone
from urllib.parse import urlparse

import requests

GAMMA = "https://gamma-api.polymarket.com"
TIMEOUT = 20
# SEC asks every automated client to send a User-Agent. Set SEC_USER_AGENT to your own
# "AppName contact@yourdomain" if you like; this generic one is fine for light use.
SEC_UA = os.environ.get("SEC_USER_AGENT", "DataPurityResearchTool research@example.org")

# Domains that ARE the raw source (official data, filings, code, chain, the market itself).
PRIMARY = [
    "sec.gov", "github.com", "polymarket.com", "etherscan.io", "polygonscan.com",
    "bls.gov", "bea.gov", "census.gov", "federalreserve.gov", "treasury.gov",
    "fred.stlouisfed.org", "eia.gov", "noaa.gov", "weather.gov", "nasa.gov",
    "congress.gov", "supremecourt.gov", "whitehouse.gov", "fec.gov", ".gov",
    "europa.eu", "ecb.europa.eu", "bankofengland.co.uk", "coinbase.com",
    "binance.com", "kraken.com", "chain.link", "coingecko.com", "coinmarketcap.com",
    "mlb.com", "nba.com", "nfl.com", "nhl.com", "fifa.com", "uefa.com", "espn.com",
    "electionresults", "sos.", "elections.", "who.int", "imf.org", "worldbank.org",
]
# Domains that REPORT on reality (useful for leads, never as the final truth).
SECONDARY = [
    "cnn.com", "foxnews.com", "nytimes.com", "washingtonpost.com", "bbc.", "reuters.com",
    "apnews.com", "bloomberg.com", "wsj.com", "ft.com", "cnbc.com", "politico.com",
    "axios.com", "theverge.com", "techcrunch.com", "coindesk.com", "cointelegraph.com",
    "theblock.co", "decrypt.co", "medium.com", "substack.com", "x.com", "twitter.com",
    "reddit.com", "youtube.com", "yahoo.com", "forbes.com", "businessinsider.com",
]

URL_RE = re.compile(r"https?://[^\s\)\]\"'<>,]+")


def classify(url: str) -> str:
    host = urlparse(url).netloc.lower()
    if any(s in host for s in SECONDARY):
        return "SECONDARY (reports on it - lead only)"
    if any(p in host for p in PRIMARY):
        return "PRIMARY (raw source - wire your bot here)"
    return "UNKNOWN (check by hand: does it create the data or repeat it?)"


def cmd_market(slug: str) -> None:
    r = requests.get(f"{GAMMA}/markets", params={"slug": slug}, timeout=TIMEOUT)
    r.raise_for_status()
    data = r.json()
    if not data:
        sys.exit(f"No market found with slug '{slug}'. Copy the slug from the market URL.")
    m = data[0]
    print(f"QUESTION : {m.get('question')}")
    print(f"ENDS     : {m.get('endDate')}")
    print(f"PRICES   : {m.get('outcomes')} -> {m.get('outcomePrices')}")
    print(f"VOLUME   : {m.get('volume')}")
    print("\nRULES (this text decides the market - read it, not the headlines):")
    print((m.get("description") or "(none)").strip())

    urls = []
    if m.get("resolutionSource"):
        urls.append(m["resolutionSource"])
    urls += URL_RE.findall(m.get("description") or "")
    urls = list(dict.fromkeys(u.rstrip(".") for u in urls))

    print("\nSOURCES NAMED IN THE RULES:")
    if not urls:
        print("  None named. The rules use words like 'official' or 'credible reporting'.")
        print("  -> Find the ORIGINAL body that announces this (government site, company")
        print("     filing, league site, on-chain data) and point your bot there.")
    for u in urls:
        print(f"  {classify(u):<62} {u}")


def cmd_github(repo: str, weeks: int = 12) -> None:
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):  # optional: raises rate limit from 60 to 5000/hour
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    since = datetime.now(timezone.utc) - timedelta(weeks=weeks)
    counts: Counter = Counter()
    url = f"https://api.github.com/repos/{repo}/commits"
    params = {"since": since.isoformat(), "per_page": 100}
    pages = 0
    while url and pages < 10:  # cap at 1000 commits to stay inside the free rate limit
        r = requests.get(url, headers=headers, params=params, timeout=TIMEOUT)
        if r.status_code == 404:
            sys.exit(f"Repo '{repo}' not found. Use the form owner/repo, e.g. ethereum/go-ethereum")
        if r.status_code == 403:
            sys.exit("GitHub rate limit hit. Wait an hour or set GITHUB_TOKEN.")
        r.raise_for_status()
        for c in r.json():
            d = datetime.fromisoformat(c["commit"]["committer"]["date"].replace("Z", "+00:00"))
            monday = (d - timedelta(days=d.weekday())).date()
            counts[monday] += 1
        url = r.links.get("next", {}).get("url")
        params = None
        pages += 1
    print(f"Commits per week for {repo} (last {weeks} weeks{', capped at 1000' if pages == 10 else ''}):")
    start = (since - timedelta(days=since.weekday())).date()
    week = start
    series = []
    while week <= datetime.now(timezone.utc).date():
        n = counts.get(week, 0)
        series.append(n)
        print(f"  week of {week}  {n:>4}  {'#' * min(n, 60)}")
        week += timedelta(weeks=1)
    if len(series) >= 8:
        early, late = sum(series[: len(series) // 2]), sum(series[len(series) // 2 :])
        trend = "UP" if late > early * 1.2 else "DOWN" if late < early * 0.8 else "FLAT"
        print(f"\nFirst half: {early} commits, second half: {late} -> trend {trend}")


def cmd_sec(ticker: str, limit: int = 15) -> None:
    h = {"User-Agent": SEC_UA}
    t = requests.get("https://www.sec.gov/files/company_tickers.json", headers=h, timeout=TIMEOUT)
    t.raise_for_status()
    match = next((v for v in t.json().values() if v["ticker"].upper() == ticker.upper()), None)
    if not match:
        sys.exit(f"Ticker '{ticker}' not found at the SEC.")
    cik = str(match["cik_str"]).zfill(10)
    time.sleep(0.2)  # be polite: SEC allows max 10 requests/second
    s = requests.get(f"https://data.sec.gov/submissions/CIK{cik}.json", headers=h, timeout=TIMEOUT)
    s.raise_for_status()
    rec = s.json()["filings"]["recent"]
    wanted = {"10-K", "10-Q", "8-K", "4", "S-1", "DEF 14A"}
    print(f"{match['title']} (CIK {cik}) - latest official filings:")
    shown = 0
    for form, date, acc, doc in zip(rec["form"], rec["filingDate"], rec["accessionNumber"], rec["primaryDocument"]):
        if form not in wanted:
            continue
        link = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-', '')}/{doc}"
        print(f"  {date}  {form:<8} {link}")
        shown += 1
        if shown >= limit:
            break
    print("\n8-K = something important just happened. Form 4 = insiders bought/sold shares.")


def main() -> None:
    if len(sys.argv) < 3 or sys.argv[1] not in {"market", "github", "sec"}:
        print(__doc__)
        sys.exit(1)
    cmd, arg = sys.argv[1], sys.argv[2]
    try:
        {"market": cmd_market, "github": cmd_github, "sec": cmd_sec}[cmd](arg)
    except requests.RequestException as e:
        sys.exit(f"Network/API error: {e}")


if __name__ == "__main__":
    main()
