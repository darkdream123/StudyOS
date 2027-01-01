#!/usr/bin/env python3
"""Discover Bangladesh recruitment notices from public official listing pages.

This is a discovery crawler, not an authority to declare a notice verified.
Unknown metadata remains null. Raw source URLs and excerpts are preserved.
"""
from __future__ import annotations
import hashlib, json, re, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup

SOURCES = [
    {"name": "Teletalk Alljobs", "url": "https://vas.teletalk.com.bd/clientLivejobs.php", "type": "official_aggregator"},
    {"name": "National Job Portal", "url": "https://jobsbangladesh.gov.bd/", "type": "official_aggregator"},
    {"name": "BPSC notifications", "url": "https://bpsc.gov.bd/pages/notification-circulars", "type": "official"},
    {"name": "BPSC recruitment portal", "url": "https://bpsc.teletalk.com.bd/", "type": "official"},
    {"name": "Bangladesh Bank e-Recruitment", "url": "https://erecruitment.bb.org.bd/", "type": "official"},
    {"name": "NTRCA", "url": "https://ntrca.gov.bd/", "type": "official"},
    {"name": "Directorate of Primary Education", "url": "https://dpe.gov.bd/", "type": "official"},
    {"name": "Bangladesh Railway", "url": "https://railway.gov.bd/", "type": "official"}
]
HEADERS = {"User-Agent": "StudyOS-CircularMonitor/1.0 (+https://github.com/darkdream123/StudyOS)"}
DATE_RE = re.compile(r"\b(?:\d{1,2}[-/ ](?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[-/ ]\d{2,4}|\d{1,2}[-/]\d{1,2}[-/]\d{2,4}|\d{4}-\d{2}-\d{2})\b", re.I)
KEYWORDS = re.compile(r"job|recruit|circular|নিয়োগ|নিয়োগ|বিজ্ঞপ্তি|চাকরি|পদের|application|admit card|result", re.I)

def fetch(url: str):
    response = requests.get(url, headers=HEADERS, timeout=25)
    response.raise_for_status()
    response.encoding = response.apparent_encoding or response.encoding
    return response.text

def extract(source, html):
    soup = BeautifulSoup(html, "html.parser")
    rows = []
    seen = set()
    for a in soup.find_all("a", href=True):
        title = " ".join(a.get_text(" ", strip=True).split())
        if not title or len(title) < 5:
            continue
        parent = a.find_parent(["tr", "li", "article", "div"]) or a.parent
        excerpt = " ".join(parent.get_text(" ", strip=True).split())[:1200]
        if not KEYWORDS.search(title + " " + excerpt):
            continue
        href = urljoin(source["url"], a["href"])
        parsed = urlparse(href)
        if parsed.scheme not in ("http", "https"):
            continue
        key = hashlib.sha256((title.lower() + "|" + href).encode()).hexdigest()
        if key in seen:
            continue
        seen.add(key)
        dates = DATE_RE.findall(excerpt)
        rows.append({
            "id": key[:20], "title": title, "organization": None,
            "category": "recruitment_notice", "source_name": source["name"],
            "source_type": source["type"], "source_url": href,
            "listing_url": source["url"], "discovered_at": datetime.now(timezone.utc).isoformat(),
            "published_date_text": dates[0] if dates else None,
            "deadline_text": None, "raw_excerpt": excerpt,
            "verification_status": "needs_human_review", "content_hash": key
        })
    return rows

def main():
    target = Path("data/circulars/feed.json")
    previous = {}
    if target.exists():
        try:
            previous = json.loads(target.read_text(encoding="utf-8"))
        except Exception:
            previous = {}
    old_by_hash = {item.get("content_hash"): item for item in previous.get("items", [])}
    all_rows, errors = [], []
    for source in SOURCES:
        try:
            rows = extract(source, fetch(source["url"]))
            for row in rows:
                old = old_by_hash.get(row["content_hash"])
                if old:
                    row["discovered_at"] = old.get("discovered_at", row["discovered_at"])
                all_rows.append(row)
            print(f"{source['name']}: {len(rows)} candidate links")
        except Exception as exc:
            errors.append({"source": source["name"], "error": str(exc)})
            print(f"WARN {source['name']}: {exc}", file=sys.stderr)
    dedup = {row["content_hash"]: row for row in all_rows}
    items = sorted(dedup.values(), key=lambda x: x["discovered_at"], reverse=True)
    unchanged = items == previous.get("items", []) and errors == previous.get("source_errors", [])
    payload = {
        "schema_version": 1,
        "generated_at": previous.get("generated_at") if unchanged else datetime.now(timezone.utc).isoformat(),
        "discovery_only": True,
        "verification_note": "Automatically discovered candidates. Confirm each notice on its issuing authority before relying on it.",
        "sources_checked": SOURCES,
        "source_errors": errors,
        "items": items
    }
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(payload['items'])} candidates to {target}")

if __name__ == "__main__":
    main()
