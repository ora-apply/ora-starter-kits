#!/usr/bin/env python3
"""
Check my page - a tiny validator for your GitHub Pages profile.

Uses only the Python standard library (nothing to install).

  Step 1 (live empty page with your name):
      python validate_page.py --step 1 --url https://USERNAME.github.io

  Step 2 (single page with About + LinkedIn + your photo + your CV), local files:
      python validate_page.py --step 2
      python validate_page.py --step 2 --dir C:/path/to/your/page

  Step 2, local files AND the live page:
      python validate_page.py --step 2 --url https://USERNAME.github.io

Exit code is 0 only when every check passes.
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

MIN_ABOUT_WORDS = 25
MAX_PHOTO_BYTES = 5 * 1024 * 1024   # 5 MB
MAX_CV_BYTES = 10 * 1024 * 1024     # 10 MB
IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".webp", ".gif")

LINKEDIN_RE = re.compile(r"^https://(www\.)?linkedin\.com/in/[^/\s?#]+/?([?#].*)?$", re.I)

VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input",
             "link", "meta", "param", "source", "track", "wbr"}


# ---------------------------------------------------------------- output ---

def _enable_colors():
    if not sys.stdout.isatty() and os.name != "nt":
        return False
    if os.environ.get("NO_COLOR"):
        return False
    if os.name == "nt":
        try:
            import ctypes
            k = ctypes.windll.kernel32
            h = k.GetStdHandle(-11)
            mode = ctypes.c_uint32()
            if not k.GetConsoleMode(h, ctypes.byref(mode)):
                return False
            k.SetConsoleMode(h, mode.value | 0x0004)  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
        except Exception:
            return False
    return True


USE_COLOR = _enable_colors()


def _c(text, code):
    return "\033[%sm%s\033[0m" % (code, text) if USE_COLOR else text


class Report:
    def __init__(self, title):
        self.title = title
        self.results = []  # (ok, label, hint)
        print()
        print(_c("== " + title + " ==", "1"))

    def check(self, ok, label, hint=""):
        self.results.append((bool(ok), label, hint))
        tag = _c(" PASS ", "42;30") if ok else _c(" FIX  ", "41;97")
        print("  [%s] %s" % (tag, label))
        if not ok and hint:
            print("         -> " + hint)
        return bool(ok)

    @property
    def failed(self):
        return [r for r in self.results if not r[0]]


# ------------------------------------------------------------- html parse ---

class PageParser(HTMLParser):
    """Collects the bits of the page we care about."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.unbalanced = []
        self.title = None
        self._in_title = False
        self.metas = []          # list of attribute dicts
        self.links = []          # href values of <a>
        self.link_tags = []      # <link> attribute dicts
        self.h1_texts = []
        self._h1_depth = None
        self._h1_buf = []
        self.jsonld_raw = []
        self._in_jsonld = False
        self._jsonld_buf = []
        self.main_text = []
        self._main_depth = 0
        self.about_text = []
        self._about_depth = 0
        self.body_text = []
        self._skip_depth = 0     # inside script/style
        self.has_main = False
        self.has_about = False
        self.all_text_nodes = []
        self.images = []         # <img> attribute dicts

    # -- helpers
    def _is_about(self, tag, attrs):
        a = dict(attrs)
        if (a.get("id") or "").lower() == "about":
            return True
        classes = (a.get("class") or "").lower().split()
        return "about" in classes

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._in_title = True
            self.title = ""
        if tag == "meta":
            self.metas.append(a)
        if tag == "link":
            self.link_tags.append(a)
        if tag == "a" and a.get("href"):
            self.links.append(a["href"].strip())
        if tag == "img":
            self.images.append(a)
        if tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self._in_jsonld = True
            self._jsonld_buf = []
        if tag in ("script", "style"):
            self._skip_depth += 1

        if tag == "h1" and self._h1_depth is None:
            self._h1_depth = len(self.stack)
            self._h1_buf = []

        if tag == "main":
            self.has_main = True
            self._main_depth += 1
        elif self._main_depth:
            pass

        if self._is_about(tag, attrs):
            self.has_about = True
            self._about_depth += 1

        if tag not in VOID_TAGS:
            # <p> and <li> are often left unclosed on purpose; don't be strict about them
            self.stack.append(tag)
            if self._main_depth and tag != "main":
                self._main_depth += 1
            if self._about_depth and not self._is_about(tag, attrs):
                self._about_depth += 1

    def handle_startendtag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta":
            self.metas.append(a)
        if tag == "link":
            self.link_tags.append(a)
        if tag == "img":
            self.images.append(a)

    def handle_endtag(self, tag):
        if tag in VOID_TAGS:
            return
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._in_jsonld:
            self._in_jsonld = False
            self.jsonld_raw.append("".join(self._jsonld_buf))
        if tag in ("script", "style") and self._skip_depth:
            self._skip_depth -= 1

        if tag in self.stack:
            # pop until we find the matching open tag
            while self.stack:
                t = self.stack.pop()
                if self._main_depth > 1 or (self._main_depth and t == "main"):
                    self._main_depth -= 1
                if self._about_depth:
                    self._about_depth -= 1
                if t == tag:
                    break
                if t not in ("p", "li", "option", "tr", "td", "th", "thead", "tbody"):
                    self.unbalanced.append(t)
        else:
            if tag not in ("p", "li"):
                self.unbalanced.append("/" + tag)

        if tag == "h1" and self._h1_depth is not None:
            self.h1_texts.append(" ".join("".join(self._h1_buf).split()))
            self._h1_depth = None

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_jsonld:
            self._jsonld_buf.append(data)
            return
        if self._h1_depth is not None:
            self._h1_buf.append(data)
        if self._skip_depth:
            return
        self.body_text.append(data)
        if self._main_depth:
            self.main_text.append(data)
        if self._about_depth:
            self.about_text.append(data)


def parse_html(text):
    p = PageParser()
    p.feed(text)
    p.close()
    return p


def words(chunks):
    return re.findall(r"[^\W_]+(?:['\u2019-][^\W_]+)*", " ".join(chunks), re.U)


# ------------------------------------------------------------------ fetch ---

def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "check-my-page/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            charset = r.headers.get_content_charset() or "utf-8"
            return r.status, raw.decode(charset, errors="replace"), r.geturl(), None
    except urllib.error.HTTPError as e:
        return e.code, "", url, "HTTP %s" % e.code
    except Exception as e:  # DNS error, no internet, timeout...
        return None, "", url, str(e)


def fetch_binary(url, timeout=20, limit=MAX_PHOTO_BYTES):
    """Like fetch(), but returns the raw bytes (for pictures and PDFs)."""
    req = urllib.request.Request(url, headers={"User-Agent": "check-my-page/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(limit + 1), (r.headers.get("Content-Type") or ""), None
    except urllib.error.HTTPError as e:
        return e.code, b"", "", "HTTP %s" % e.code
    except Exception as e:
        return None, b"", "", str(e)


def normalize_url(url):
    url = url.strip()
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    return url


# ------------------------------------------------------------------ steps ---

def step1(url):
    rep = Report("Step 1: live empty page with your name")
    if not url:
        rep.check(False, "A page address was given",
                  "Run: python validate_page.py --step 1 --url https://USERNAME.github.io")
        return rep
    url = normalize_url(url)
    print("  Checking " + url)
    status, body, final, err = fetch(url)
    if not rep.check(status == 200, "The page is online (HTTP 200)",
                     "Got: %s. If you just published, wait 1-2 minutes and try again. "
                     "Check the address is exactly https://USERNAME.github.io and that the "
                     "repository is named USERNAME.github.io and is public." % (err or status)):
        return rep
    try:
        p = parse_html(body)
    except Exception as e:
        rep.check(False, "The page HTML can be read", str(e))
        return rep
    h1 = [t for t in p.h1_texts if t]
    rep.check(bool(h1), "The page has a heading (<h1>) with your name",
              "Add a line like <h1>Your Name</h1> inside <body>, then Commit changes.")
    if h1:
        print("         heading found: \"%s\"" % h1[0])
        low = h1[0].lower()
        rep.check("your name" not in low and "your_name" not in low,
                  "The heading is your real name (not a placeholder)",
                  "Replace the placeholder in <h1> with your own name.")
    return rep


def find_site_dir(given):
    if given:
        return os.path.abspath(given)
    here = os.getcwd()
    if os.path.isfile(os.path.join(here, "index.html")):
        return here
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if os.path.isfile(os.path.join(script_dir, "index.html")):
        return script_dir
    return here


PLACEHOLDERS = [
    (re.compile(r"YOUR[_\s]NAME", re.I), "YOUR_NAME", "Replace YOUR_NAME with your own name (check the <title>, the <h1>, the description and the JSON-LD block)."),
    (re.compile(r"your-linkedin", re.I), "your-linkedin-handle", "Replace your-linkedin-handle in the LinkedIn link with the end of your own LinkedIn address."),
    (re.compile(r"YOUR_LINKEDIN_URL", re.I), "YOUR_LINKEDIN_URL", "In the JSON-LD block near the top, replace YOUR_LINKEDIN_URL with your full LinkedIn address."),
    (re.compile(r"USERNAME\.github\.io", re.I), "USERNAME.github.io", "Replace USERNAME.github.io with your own page address, e.g. yourusername.github.io."),
    (re.compile(r"example\.com", re.I), "example.com", "Replace you@example.com with your own email address (or delete the email link)."),
    (re.compile(r"Write one short line about what you do", re.I), "JSON-LD description placeholder", "In the JSON-LD block, replace \"Write one short line about what you do.\" with one real sentence about you."),
]


def check_page_content(rep, html, css_exists, css_note=""):
    # parse
    try:
        p = parse_html(html)
        parsed = True
    except Exception as e:
        parsed = False
        p = None
        rep.check(False, "index.html can be read as HTML", str(e))
    if parsed:
        serious = [t for t in p.unbalanced]
        rep.check(not serious, "index.html is valid HTML (tags opened and closed properly)",
                  "These tags look unmatched: %s. Make sure every <tag> has its </tag>." % ", ".join(sorted(set(serious))[:6]))

    if css_exists is not None:
        rep.check(css_exists, "style.css is next to index.html",
                  css_note or "Copy style.css from the design folder into the same folder as index.html.")

    if not parsed:
        return

    # placeholders
    leftovers = []
    for rx, name, hint in PLACEHOLDERS:
        if rx.search(html):
            leftovers.append((name, hint))
    rep.check(not leftovers, "No leftover placeholders",
              "Still in the page: " + ", ".join(n for n, _ in leftovers) if leftovers else "")
    for _, hint in leftovers:
        print("            - " + hint)

    # heading
    h1 = [t for t in p.h1_texts if t]
    rep.check(bool(h1), "The page has a main heading (<h1>) with your name",
              "Keep one <h1> with your name near the top of the page.")

    # about
    about_chunks = p.about_text if p.has_about else (p.main_text if p.has_main else p.body_text)
    about_words = words(about_chunks)
    where = "About section" if p.has_about else ("<main>" if p.has_main else "page")
    rep.check(p.has_main or p.has_about, "The page has a <main> / About section",
              "Keep the <main> ... </main> and the <section id=\"about\"> part of the template.")
    rep.check(len(about_words) >= MIN_ABOUT_WORDS,
              "The %s has a real introduction (at least %d words, found %d)" % (where, MIN_ABOUT_WORDS, len(about_words)),
              "Write 2-3 sentences about yourself in the About section, in your own words.")
    about_str = " ".join(about_chunks)
    rep.check(not re.search(r"coming\s*soon", about_str, re.I),
              "The About section is written (no 'coming soon' text)",
              "Replace the 'coming soon' text in the About section with a few sentences about you.")

    # LinkedIn
    li = [h for h in p.links if "linkedin.com" in h.lower()]
    good = [h for h in li if LINKEDIN_RE.match(h) and "your-linkedin" not in h.lower()]
    if not li:
        hint = "Add a link like https://www.linkedin.com/in/your-profile-name"
    elif not good:
        hint = "Found: %s. It should look like https://www.linkedin.com/in/your-profile-name (start with https://)." % ", ".join(li[:3])
    else:
        hint = ""
    rep.check(bool(good), "There is a valid LinkedIn profile link", hint)

    # title
    rep.check(bool(p.title and p.title.strip()), "The page has a <title>",
              "Add <title>Your Name</title> inside <head>. It shows on the browser tab.")

    # viewport
    vp = [m for m in p.metas if (m.get("name") or "").lower() == "viewport"]
    rep.check(bool(vp) and "width=device-width" in (vp[0].get("content") or "").replace(" ", ""),
              "The page is mobile-friendly (viewport meta tag)",
              'Add <meta name="viewport" content="width=device-width, initial-scale=1"> inside <head>.')

    # JSON-LD
    person = None
    bad_json = False
    for raw in p.jsonld_raw:
        try:
            data = json.loads(raw)
        except Exception:
            bad_json = True
            continue
        items = data if isinstance(data, list) else data.get("@graph", [data]) if isinstance(data, dict) else []
        for it in items:
            if isinstance(it, dict):
                t = it.get("@type")
                if t == "Person" or (isinstance(t, list) and "Person" in t):
                    person = it
    if person is None:
        hint = ("The JSON-LD block has a JSON mistake (a missing comma or quote?). " if bad_json else "") + \
               'Keep the <script type="application/ld+json"> block with "@type": "Person" in <head>.'
    rep.check(person is not None, "There is a valid structured-data (JSON-LD) Person block", hint)
    if person is not None:
        name = str(person.get("name") or "")
        same = person.get("sameAs") or []
        if isinstance(same, str):
            same = [same]
        same_ok = any(LINKEDIN_RE.match(str(s).strip()) and "your-linkedin" not in str(s).lower() for s in same)
        rep.check(bool(name.strip()) and not re.search(r"YOUR[_\s]NAME", name, re.I),
                  "The JSON-LD block has your real name",
                  'Set "name": "Your Real Name" in the JSON-LD block.')
        rep.check(same_ok, "The JSON-LD block links to your LinkedIn",
                  'Set "sameAs": ["https://www.linkedin.com/in/your-profile-name"] in the JSON-LD block.')


# ------------------------------------------------------------------- photo ---

def looks_like_image(data):
    return (data[:3] == b"\xff\xd8\xff" or          # JPEG
            data[:8] == b"\x89PNG\r\n\x1a\n" or    # PNG
            data[:6] in (b"GIF87a", b"GIF89a") or    # GIF
            (data[:4] == b"RIFF" and data[8:12] == b"WEBP"))


def find_photo_src(html):
    """Return the src of the local picture the page uses (photo.jpg if present), or None."""
    try:
        imgs = parse_html(html).images
    except Exception:
        return None
    local = []
    for a in imgs:
        src = (a.get("src") or "").strip()
        if not src or re.match(r"^(https?:)?//|^data:", src, re.I):
            continue
        clean = src.split("?")[0].split("#")[0]
        if clean.lower().endswith(IMAGE_EXTS):
            local.append(clean)
    for s in local:
        if os.path.basename(s).lower() == "photo.jpg":
            return s
    return local[0] if local else None


PHOTO_REF_HINT = ('Add your picture to the page with a line like '
                  '<img src="photo.jpg" alt="Your Name" class="avatar"> '
                  '(the designs already have this line, so keep it).')
PHOTO_MISSING_HINT = ("Save a friendly, well-lit photo of yourself, rename it to exactly photo.jpg "
                      "(not photo.jpg.jpg or Photo.JPG), and put it in the same folder as index.html "
                      "and style.css. On GitHub: Add file -> Upload files, then Commit changes.")


def mb(n):
    return "%.1f MB" % (n / (1024.0 * 1024.0))


def check_photo_local(rep, site_dir, html):
    src = find_photo_src(html)
    rep.check(src is not None, "index.html shows your photo (an <img> pointing to photo.jpg)", PHOTO_REF_HINT)
    name = src or "photo.jpg"
    path = os.path.normpath(os.path.join(site_dir, name))
    if not rep.check(os.path.isfile(path), "%s is in the same folder as index.html" % name,
                     "%s is missing. %s" % (name, PHOTO_MISSING_HINT)):
        return
    size = os.path.getsize(path)
    if not rep.check(size > 0, "%s is not empty" % name,
                     "%s is empty (0 bytes). Save the photo again and replace the file." % name):
        return
    rep.check(size <= MAX_PHOTO_BYTES, "%s is a good size (under 5 MB, it is %s)" % (name, mb(size)),
              "%s is %s, which is too big for a web page. Make it smaller: open it in the Windows "
              "Photos app, click the three dots (...) -> Resize, choose a smaller size, and save." % (name, mb(size)))
    try:
        with open(path, "rb") as f:
            head = f.read(16)
        rep.check(looks_like_image(head), "%s is a real picture file" % name,
                  "%s does not look like a picture. Open your photo, use Save as / Export and choose JPEG, "
                  "then rename it to photo.jpg." % name)
    except Exception as e:
        rep.check(False, "%s can be opened" % name, str(e))


def check_photo_live(rep, page_url, final_url, html):
    src = find_photo_src(html)
    rep.check(src is not None, "The live page shows your photo (an <img> pointing to photo.jpg)", PHOTO_REF_HINT)
    name = src or "photo.jpg"
    base = final_url if final_url.endswith("/") else final_url + "/"
    photo_url = urljoin(base, name)
    status, data, ctype, err = fetch_binary(photo_url)
    if not rep.check(status == 200, "%s is online at %s (HTTP 200)" % (name, photo_url),
                     "Got: %s. Upload %s to your USERNAME.github.io repository next to index.html "
                     "(Add file -> Upload files -> Commit changes), wait 1-2 minutes, and check again. "
                     "Also check the file name is exactly photo.jpg." % (err or status, name)):
        return
    size = len(data)
    rep.check(size > 0, "The online %s is not empty" % name,
              "The online %s is empty. Upload the photo again." % name)
    rep.check(size <= MAX_PHOTO_BYTES, "The online %s is a good size (under 5 MB)" % name,
              "The online %s is bigger than 5 MB. Upload a smaller version of the photo." % name)
    if size > 0:
        rep.check(looks_like_image(data), "The online %s is a real picture file" % name,
                  "%s online is not a picture (maybe a 'page not found' page). Check the file name and upload it again." % name)


# ---------------------------------------------------------------------- cv ---

def find_cv_href(html):
    """Return the href of the link to cv.pdf on the page, or None."""
    try:
        links = parse_html(html).links
    except Exception:
        return None
    local = []
    for h in links:
        h = h.strip()
        if not h or re.match(r"^(https?:)?//|^mailto:|^#", h, re.I):
            continue
        clean = h.split("?")[0].split("#")[0]
        if clean.lower().endswith(".pdf"):
            local.append(clean)
    for h in local:
        if os.path.basename(h).lower() == "cv.pdf":
            return h
    return local[0] if local else None


CV_REF_HINT = ('Add a CV link to the page, for example '
               '<a href="cv.pdf" target="_blank" rel="noopener">CV</a> '
               'next to your LinkedIn button (the designs already have this link, so keep it).')
CV_MISSING_HINT = ("Put your CV, saved as a PDF and named exactly cv.pdf (not cv.pdf.pdf or CV.PDF), "
                   "in the same folder as index.html and style.css. On GitHub: open your "
                   "USERNAME.github.io repository, click Add file -> Upload files, drop cv.pdf in, "
                   "then Commit changes.")


def check_cv_bytes(rep, data, where):
    size = len(data)
    rep.check(size > 0, "%s is not empty" % where,
              "%s is empty (0 bytes). Export your CV as a PDF again and replace the file." % where)
    if size > 0:
        rep.check(data[:4] == b"%PDF", "%s is a real PDF file" % where,
                  "%s does not look like a PDF (maybe a Word file that was renamed, or a 'page not found' page). "
                  "In Word use File -> Save As (or Export) and choose PDF, then name it cv.pdf." % where)
    rep.check(size <= MAX_CV_BYTES, "%s is a good size (under 10 MB, it is %s)" % (where, mb(size)),
              "%s is bigger than 10 MB. Make the PDF smaller (fewer or smaller images) and upload it again." % where)


def check_cv_local(rep, site_dir, html):
    href = find_cv_href(html)
    rep.check(href is not None, "index.html links to your CV (cv.pdf)", CV_REF_HINT)
    name = href or "cv.pdf"
    path = os.path.normpath(os.path.join(site_dir, name))
    if not rep.check(os.path.isfile(path), "%s is in the same folder as index.html" % name,
                     "%s is missing. %s" % (name, CV_MISSING_HINT)):
        return
    try:
        with open(path, "rb") as f:
            data = f.read()
        check_cv_bytes(rep, data, name)
    except Exception as e:
        rep.check(False, "%s can be opened" % name, str(e))


def check_cv_live(rep, final_url, html):
    href = find_cv_href(html)
    rep.check(href is not None, "The live page links to your CV (cv.pdf)", CV_REF_HINT)
    name = href or "cv.pdf"
    base = final_url if final_url.endswith("/") else final_url + "/"
    cv_url = urljoin(base, name)
    status, data, ctype, err = fetch_binary(cv_url, limit=MAX_CV_BYTES)
    if not rep.check(status == 200, "%s is online at %s (HTTP 200)" % (name, cv_url),
                     "Got: %s. Upload %s to your USERNAME.github.io repository next to index.html "
                     "(Add file -> Upload files -> Commit changes), wait 1-2 minutes, and check again. "
                     "Also check the file name is exactly cv.pdf." % (err or status, name)):
        return
    check_cv_bytes(rep, data, "The online " + name)


def step2(site_dir, url):
    reports = []
    rep = Report("Step 2: your page on this computer (%s)" % site_dir)
    reports.append(rep)
    index = os.path.join(site_dir, "index.html")
    css = os.path.join(site_dir, "style.css")
    if not rep.check(os.path.isfile(index), "index.html exists in this folder",
                     "Put validate_page.py and check_my_page.bat in the same folder as index.html, "
                     "or run with --dir PATH_TO_FOLDER."):
        return reports
    with open(index, "r", encoding="utf-8", errors="replace") as f:
        html = f.read()
    css_ok = os.path.isfile(css)
    linked = "style.css" in html
    check_page_content(rep, html, css_ok)
    if css_ok:
        rep.check(linked, "index.html uses style.css",
                  'Add <link rel="stylesheet" href="style.css"> inside <head>.')
    check_photo_local(rep, site_dir, html)
    check_cv_local(rep, site_dir, html)

    if url:
        url = normalize_url(url)
        live = Report("Step 2: your live page (%s)" % url)
        reports.append(live)
        status, body, final, err = fetch(url)
        if live.check(status == 200, "The live page is online (HTTP 200)",
                      "Got: %s. Wait 1-2 minutes after committing, then check again." % (err or status)):
            css_url = urljoin(final if final.endswith("/") else final + "/", "style.css")
            s2, _, _, _ = fetch(css_url)
            check_page_content(live, body, s2 == 200,
                               "style.css was not found at %s. Upload style.css to the repository too." % css_url)
            check_photo_live(live, url, final, body)
            check_cv_live(live, final, body)
            try:
                if parse_html(body).h1_texts and parse_html(html).h1_texts and \
                        parse_html(body).h1_texts[0] != parse_html(html).h1_texts[0]:
                    print("         note: the live heading differs from your local file - "
                          "maybe the latest change is not published yet.")
            except Exception:
                pass
    return reports


# ------------------------------------------------------------------- main ---

def main(argv=None):
    ap = argparse.ArgumentParser(description="Check your GitHub Pages profile page.")
    ap.add_argument("--step", type=int, choices=[1, 2], required=True, help="1 = live empty page, 2 = About + LinkedIn + photo + CV page")
    ap.add_argument("--url", help="your live page, e.g. https://USERNAME.github.io")
    ap.add_argument("--dir", help="folder that contains index.html (default: current folder)")
    args = ap.parse_args(argv)

    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    if args.step == 1:
        reports = [step1(args.url)]
    else:
        reports = step2(find_site_dir(args.dir), args.url)

    total_failed = sum(len(r.failed) for r in reports)
    print()
    if total_failed == 0:
        print(_c(" All checks passed. Nice work! ", "42;30"))
        return 0
    print(_c(" %d thing(s) to fix. " % total_failed, "41;97") +
          " Each FIX line above says what to change. Fix them, save, and run the check again.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
