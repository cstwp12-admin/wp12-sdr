"""Quick check of the published app, run by GitHub after every upload (.github/workflows/check.yml).
It needs only the published files (no source): version numbers agree, every file the app and the docs site need is
there, the app opens without script errors and makes a PDF report from the sample photos, and the docs links work.
Run on a computer too:  python .github/smoke.py"""
import asyncio, functools, glob, html.parser, http.server, json, os, re, sys, threading, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
results = []


def check(name, ok, info=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  ({info})"), flush=True)


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f: return f.read()


class Links(html.parser.HTMLParser):
    def __init__(self): super().__init__(); self.refs = []
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src") and v: self.refs.append(v)


def files_and_versions():
    need = ["index.html", "sw.js", "manifest.webmanifest", "setup.json", "icon-192.png", "icon-512.png", "heic2any.min.js",
            "jsqr.min.js", "pdfjs.min.js", "pdfjs.worker.min.js", "CHANGELOG.md", "docs/index.html", "docs/user-guide.html",
            "docs/changelog.html", "docs/news.html", ".nojekyll"]
    missing = [f for f in need if not os.path.exists(os.path.join(ROOT, f))]
    check("all files the app and the docs site need are there", not missing, ", ".join(missing))
    idx, sw = read("index.html"), read("sw.js")
    ver = (re.search(r'APP_VERSION = "([\d.]+)', idx) or [None, ""])[1]
    top = (re.search(r"^\| (\d+\.\d+\.\d+) \|", read("CHANGELOG.md"), re.M) or [None, ""])[1]
    check(f"app version {ver} is the newest row of the change log", ver and ver == top, f"app {ver}, change log {top}")
    c1 = (re.search(r'APP_CACHE = "([^"]+)"', idx) or [None, ""])[1]
    c2 = (re.search(r'const C="([^"]+)"', sw) or [None, ""])[1]
    check(f"the app and sw.js name the same cache ({c2})", c1 and c1 == c2, f"index.html {c1}, sw.js {c2}")
    pre = json.loads((re.search(r"const PRE=(\[[^\]]*\])", sw) or [None, "[]"])[1])
    gone = [f for f in pre if f not in ("./",) and not os.path.exists(os.path.join(ROOT, f))]
    check("every file sw.js keeps for offline use is there", not gone, ", ".join(gone))
    try: json.loads(read("setup.json")); json.loads(read("manifest.webmanifest")); ok = True
    except Exception as e: ok = False; err = str(e)
    check("setup.json and the manifest are valid", ok, "" if ok else err)


def docs_links():
    bad = []
    for page in sorted(glob.glob(os.path.join(ROOT, "docs", "*.html"))):
        p = Links(); p.feed(open(page, encoding="utf-8").read())
        for r in p.refs:
            if re.match(r"^(https?:|mailto:|tel:|#|data:|javascript:)", r): continue
            path = urllib.parse.unquote(r.split("#")[0].split("?")[0])
            if not path: continue
            full = os.path.normpath(os.path.join(os.path.dirname(page), path))
            if not os.path.exists(full): bad.append(f"{os.path.basename(page)} → {r}")
    check("every link and picture on the docs site points to a file that is there", not bad, "; ".join(bad[:8]))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


async def app_opens():
    from playwright.async_api import async_playwright
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 8890), functools.partial(Quiet, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch()
            ctx = await b.new_context(viewport={"width": 390, "height": 844}, service_workers="block")
            pg = await ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.goto("http://127.0.0.1:8890/"); await pg.wait_for_timeout(1500)
            await pg.click("#btn-sample"); await pg.wait_for_function("photos.length === 4", timeout=20000)
            await pg.evaluate("report.team = 'CST'; report.name = 'Smoke Test'; renderReportForm()")
            await pg.click("#btn-generate"); await pg.wait_for_timeout(500)
            size = await pg.evaluate("(async () => (await getPDF()).size)()")
            check("the app opens and makes a PDF report from the sample photos", size > 20000, f"{size} bytes")
            await pg.click("#output [data-close]"); await pg.click("#btn-settings"); await pg.wait_for_timeout(300)
            t = await pg.inner_text("#st-info")
            ver = (re.search(r'APP_VERSION = "([\d.]+)', read("index.html")) or [None, ""])[1]
            check("Setup shows the app version", ver and ver in t, t[:80])
            check("no script errors while doing this", not errs, "; ".join(errs)[:300])
            await b.close()
    finally:
        srv.shutdown()


def main():
    files_and_versions(); docs_links()
    try: asyncio.run(app_opens())
    except ImportError: print("SKIP browser checks: install with  pip install playwright && python -m playwright install chromium")
    print(f"{sum(results)} of {len(results)} checks passed", flush=True)
    sys.exit(0 if all(results) else 1)


main()
