#!/usr/bin/env python3
"""
Tests for Commons_VI_FI_QI_finder.html  (Python stdlib only, no Node).

It queries the LIVE Wikimedia Commons API exactly the way the tool does -
one request per batch, checking each file against the three master
assessment categories - and asserts the detected QI/FP/VI types for a set
of hand-verified files. It also checks the HTML still contains those three
markers, so the code under test can't silently drift from the test.

Run:  python3 test_assessment.py
"""
import json
import os
import sys
import time
from urllib.parse import urlencode
from urllib.request import urlopen, Request

API = "https://commons.wikimedia.org/w/api.php"
HTML = os.path.join(os.path.dirname(__file__), "Commons_VI_FI_QI_finder.html")

# The three assessment categories the tool checks (must match the HTML).
MASTERS = {
    "Category:Quality images":                         "QI",
    "Category:Featured pictures on Wikimedia Commons":  "FP",
    "Category:Valued images sorted by promotion date":  "VI",
}

# Files verified by hand on commons.wikimedia.org -> expected award types.
EXPECT = {
    "File:Schwäbisch Hall - Altstadt - Salinenstraße - Ansicht von NNW (1).jpg": ["FP"],
    "File:Juan Carlos I of Spain 2007.jpg":            ["QI", "VI"],  # Wikipedia-FP must NOT leak in
    "File:!-tylewice-wiatrak-windmill-abri-2013.jpg":  ["QI"],        # also has a Wikipedia-FP category
    "File:Example.jpg":                                [],            # not assessed
}

passed = failed = 0


def check(name, got, want):
    global passed, failed
    if got == want:
        passed += 1
        print(f"  PASS  {name}")
    else:
        failed += 1
        print(f"  FAIL  {name}\n          got : {got}\n          want: {want}")


def detect(cat_titles):
    """Map the master categories a file has to its award types (sorted)."""
    return sorted({MASTERS[c] for c in cat_titles if c in MASTERS})


def assess_batch(titles):
    """Mirror of the tool's assessBatch(): one clcategories request per batch."""
    params = {
        "action": "query",
        "titles": "|".join(titles),
        "prop": "imageinfo|categories",
        "clcategories": "|".join(MASTERS.keys()),
        "cllimit": "max",
        "iiprop": "url|thumburl|user|timestamp",
        "iiurlwidth": "300",
        "format": "json",
        "origin": "*",
        "maxlag": "5",
    }
    url = API + "?" + urlencode(params)
    for attempt in range(4):
        try:
            req = Request(url, headers={"User-Agent": "AssessmentCheckerTest/1.0"})
            data = json.load(urlopen(req, timeout=30))
            if "error" in data:            # e.g. maxlag - back off and retry
                time.sleep(1 + attempt)
                continue
            out = {}
            for page in data["query"]["pages"].values():
                if "missing" in page:
                    continue
                cats = [c["title"] for c in page.get("categories", [])]
                out[page["title"]] = {
                    "types": detect(cats),
                    "info_ok": bool(page.get("imageinfo")),
                }
            return out
        except Exception as e:             # noqa
            if attempt == 3:
                raise
            time.sleep(1 + attempt)
    return {}


def test_html_consistency():
    print("\n-- HTML consistency (markers still present, old bug gone) --")
    html = open(HTML, encoding="utf-8").read()
    for cat in MASTERS:
        check(f"HTML contains '{cat}'", cat in html, True)
    check("HTML uses clcategories", "clcategories" in html, True)
    check("old VI bug string removed", "Commons:Valued images" in html, False)


def test_live():
    print("\n-- Live Commons detection (all three award types) --")
    try:
        results = assess_batch(list(EXPECT.keys()))
    except Exception as e:                 # noqa
        print(f"  SKIP  network unavailable: {e}")
        return
    for title, want in EXPECT.items():
        got = results.get(title, {}).get("types", [])
        check("live: " + title.replace("File:", ""), got, want)
    # every assessed result must also carry display data (thumb + uploader)
    complete = all(r["info_ok"] for t, r in results.items() if r["types"])
    check("live: assessed results have imageinfo", complete, True)


if __name__ == "__main__":
    test_html_consistency()
    test_live()
    print(f"\n==============\n  {passed} passed, {failed} failed\n")
    sys.exit(1 if failed else 0)
