# Commons Assessment Checker

A tool to find which images in a Wikimedia Commons category (and its
subcategories) have been awarded one of the three Commons assessments:

- **Quality Image (QI)**
- **Featured Picture (FP)**
- **Valued Image (VI)**

It is a single, self-contained HTML file. There is no server, no build
step, and no third-party libraries. It talks directly to the public
Wikimedia Commons API from the browser. It contains no AI or tracking of
image data.

## Files

| File | Purpose |
|------|---------|
| `Commons_VI_FI_QI_finder.html` | The tool. Open it in a browser. |
| `test_assessment.py` | Tests for the detection logic (Python, standard library only). |
| `requirements.txt` | Notes on what is needed (nothing to install for the tool). |

## How to run

You do NOT need Python or any installation to use the tool. It is just an
HTML file that runs in a web browser.

**Option 1 - just open it (no Python needed).** Double-click
`Commons_VI_FI_QI_finder.html`, or drag it into a browser window. This is
all most people need.

**Option 2 - serve it locally (optional).** Only if Option 1 is blocked by
your browser's local-file security settings. Any of these work; pick one
you already have:

- Python: `python3 -m http.server 8000`
- Node.js: `npx serve`
- VS Code: the "Live Server" extension (right-click the file, "Open with
  Live Server").

Then open the address it prints, for example
http://127.0.0.1:8000/Commons_VI_FI_QI_finder.html

If you do not have Python or Node, just use Option 1.

## How to use

1. Type a category name. As you type, a dropdown suggests real Commons
   categories with their item counts, so `madhya` finds `Madhya Pradesh`.
   This also handles the case-sensitivity of Commons category names.
2. Pick a depth (0 = the category only, up to 5 levels of subcategories).
3. Click **Check Category**.
4. Results appear one depth level at a time, so you see matches from the
   shallow levels while deeper levels are still being scanned.

Extra controls:

- **Show:** checkboxes to display only Quality, Featured, or Valued images.
- **Sort by date:** newest or oldest upload first.
- **Stop** button to cancel a long scan.
- **Sound On / Off** for the completion chime.
- **Dark Mode** toggle.

## How it works

Each Commons assessment template always adds the file to one master
category. The tool checks each file against exactly those three
categories in a single batched API request (up to 50 files per request),
which is efficient and avoids false positives (for example, a Wikipedia
featured picture is not counted as a Commons featured picture).

| Award | Category checked |
|-------|------------------|
| QI | `Category:Quality images` |
| FP | `Category:Featured pictures on Wikimedia Commons` |
| VI | `Category:Valued images sorted by promotion date` |

## Running the tests

```
python3 test_assessment.py
```

The tests query the live Wikimedia Commons API for a set of known files
and confirm the three award types are detected correctly (including that
a Wikipedia featured picture is not mistaken for a Commons one). They also
check the HTML still contains the three category markers. No packages to
install; Python 3.6+ standard library only.

## Credit

Created by Suyash Dwivedi. Powered by the Wikimedia Commons API.
