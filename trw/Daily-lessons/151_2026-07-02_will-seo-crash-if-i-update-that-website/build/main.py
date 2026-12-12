#!/usr/bin/env python3
"""
SEO-safe redesign checker  (lesson 151 - "Will SEO crash if I update that website?")

What it does:
  1. Reads every URL the OLD site has (from its sitemap.xml, or a plain text list).
  2. For each URL, looks up the same path on the NEW site (usually a staging /
     preview address), following any redirect you planned in redirects.csv.
  3. Compares old vs new: status code (200 / 301 / 404), <title>, meta description,
     H1, canonical tag, and "noindex" tags.
  4. Writes report.csv and prints a PASS / FAIL summary.

If anything is FAIL, do NOT publish. Fix it, run again.

Usage examples:
  python main.py --old https://titanstudy.com/sitemap.xml --new https://staging.titanstudy.com
  python main.py --old urls.txt --new https://staging.titanstudy.com --redirects redirects.csv
  python main.py --old https://titanstudy.com/sitemap.xml --new https://titanstudy.com   (after launch)

redirects.csv format (header row required):
  old_path,new_path
  /old-quiz-page,/quizzes/gcse-maths
"""
import argparse
import csv
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlparse, urljoin

import requests

UA = {"User-Agent": "Mozilla/5.0 (compatible; seo-redesign-check/1.0)"}
TIMEOUT = 20


class PageInfo(HTMLParser):
    """Pulls the SEO-relevant bits out of an HTML page."""

    def __init__(self):
        super().__init__()
        self.title = ""
        self.h1 = ""
        self.description = ""
        self.canonical = ""
        self.noindex = False
        self._in_title = False
        self._in_h1 = False

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "title":
            self._in_title = True
        elif tag == "h1" and not self.h1:
            self._in_h1 = True
        elif tag == "meta":
            name = a.get("name", "").lower()
            if name == "description":
                self.description = a.get("content", "").strip()
            if name in ("robots", "googlebot") and "noindex" in a.get("content", "").lower():
                self.noindex = True
        elif tag == "link" and "canonical" in a.get("rel", "").lower():
            self.canonical = a.get("href", "").strip()

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "h1":
            self._in_h1 = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif self._in_h1:
            self.h1 += data


def clean(s):
    return re.sub(r"\s+", " ", s or "").strip()


def load_old_urls(source):
    """Return a list of URLs from a sitemap URL/file or a plain text list."""
    if source.startswith("http"):
        text = requests.get(source, headers=UA, timeout=TIMEOUT).text
    else:
        with open(source, encoding="utf-8") as f:
            text = f.read()
    if "<urlset" in text or "<sitemapindex" in text:
        root = ET.fromstring(text.encode("utf-8"))
        locs = [el.text.strip() for el in root.iter() if el.tag.endswith("loc") and el.text]
        if "<sitemapindex" in text:  # sitemap of sitemaps -> open each child
            urls = []
            for child in locs:
                urls += load_old_urls(child)
            return urls
        return locs
    return [line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")]


def load_redirects(path):
    if not path:
        return {}
    with open(path, encoding="utf-8") as f:
        return {r["old_path"].strip(): r["new_path"].strip() for r in csv.DictReader(f)}


def fetch(url):
    """Fetch a URL, following redirects. Returns (final_status, final_url, hops, PageInfo|None)."""
    try:
        r = requests.get(url, headers=UA, timeout=TIMEOUT, allow_redirects=True)
    except requests.RequestException as e:
        return f"ERROR {type(e).__name__}", url, [], None
    hops = [f"{h.status_code}" for h in r.history]
    info = None
    if r.status_code == 200 and "html" in r.headers.get("Content-Type", ""):
        info = PageInfo()
        info.feed(r.text)
        if r.headers.get("X-Robots-Tag", "").lower().find("noindex") >= 0:
            info.noindex = True
    return r.status_code, r.url, hops, info


def main():
    p = argparse.ArgumentParser(description="Check a redesigned site keeps every old URL alive and SEO-intact.")
    p.add_argument("--old", required=True, help="Old sitemap URL, sitemap file, or text file with one URL per line")
    p.add_argument("--new", required=True, help="Base URL of the NEW site, e.g. https://staging.titanstudy.com")
    p.add_argument("--redirects", help="CSV with old_path,new_path for pages whose address changes")
    p.add_argument("--out", default="report.csv")
    p.add_argument("--skip-old", action="store_true", help="Don't fetch the old site (e.g. it is already replaced)")
    args = p.parse_args()

    old_urls = load_old_urls(args.old)
    redirects = load_redirects(args.redirects)
    new_base = args.new.rstrip("/")
    print(f"Checking {len(old_urls)} old URLs against {new_base} ...\n")

    rows, fails, warns = [], 0, 0
    for old_url in old_urls:
        path = urlparse(old_url).path or "/"
        planned = redirects.get(path)
        new_url = new_base + path

        old_info = None
        if not args.skip_old:
            _, _, _, old_info = fetch(old_url)

        status, final_url, hops, new_info = fetch(new_url)
        problems, notes = [], []

        if status != 200:
            problems.append(f"new site returns {status}")
        if planned:
            if urlparse(final_url).path.rstrip("/") != planned.rstrip("/"):
                problems.append(f"should redirect to {planned} but lands on {urlparse(final_url).path}")
            elif hops and hops[0] not in ("301", "308"):
                problems.append(f"redirect is {hops[0]} (temporary) - use 301 (permanent)")
        elif hops and urlparse(final_url).path.rstrip("/") != path.rstrip("/"):
            notes.append(f"redirects to {urlparse(final_url).path} - is that planned? add it to redirects.csv")

        if new_info:
            if new_info.noindex:
                problems.append("NOINDEX tag present - Google will drop this page")
            if not clean(new_info.title):
                problems.append("missing <title>")
            if not clean(new_info.h1):
                notes.append("no H1 heading")
            if not new_info.description:
                notes.append("no meta description")
            if new_info.canonical:
                canon_path = urlparse(urljoin(final_url, new_info.canonical))
                if canon_path.path.rstrip("/") != urlparse(final_url).path.rstrip("/"):
                    notes.append(f"canonical points elsewhere: {new_info.canonical}")
                if "staging" in canon_path.netloc and "staging" not in new_base:
                    problems.append("canonical still points at staging domain")
            if old_info:
                if clean(old_info.title) and clean(old_info.title) != clean(new_info.title):
                    notes.append(f"title changed: '{clean(old_info.title)}' -> '{clean(new_info.title)}'")
                if clean(old_info.h1) and clean(old_info.h1) != clean(new_info.h1):
                    notes.append("H1 changed")

        verdict = "FAIL" if problems else ("CHECK" if notes else "PASS")
        fails += verdict == "FAIL"
        warns += verdict == "CHECK"
        print(f"[{verdict:5}] {path}  {'; '.join(problems + notes)}")
        rows.append({
            "verdict": verdict, "old_url": old_url, "new_url": new_url, "final_url": final_url,
            "status": status, "redirect_hops": " > ".join(hops),
            "old_title": clean(old_info.title) if old_info else "",
            "new_title": clean(new_info.title) if new_info else "",
            "problems": "; ".join(problems), "notes": "; ".join(notes),
        })

    with open(args.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["verdict"])
        w.writeheader()
        w.writerows(rows)

    print(f"\n{len(rows)} URLs | {len(rows) - fails - warns} PASS | {warns} CHECK | {fails} FAIL  -> {args.out}")
    if fails:
        print("DO NOT PUBLISH. Fix every FAIL, then run again.")
        sys.exit(1)
    print("No hard failures. Read every CHECK line, then do the manual checklist before going live.")


if __name__ == "__main__":
    main()
