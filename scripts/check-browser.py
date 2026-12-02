"""Browser layout and navigation regression checks against the built site."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import functools
import http.server
import tempfile
import shutil
import threading

with tempfile.TemporaryDirectory() as root:
    shutil.copytree("_site", Path(root) / "trionix-gaming")
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_port}/trionix-gaming"
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            output = Path("browser-check")
            output.mkdir(exist_ok=True)
            errors = []
            for width in (1440, 1024, 390, 320):
                page = browser.new_page(viewport={"width": width, "height": 900}, device_scale_factor=1)
                page.on("pageerror", lambda error: errors.append(str(error)))
                for lang, prefix, opposite in (("en", "", "/ru"), ("ru", "/ru", "")):
                    for name, route in (("home", "/"), ("library", "/docs/"), ("windows", "/docs/windows/windows-11/"), ("game", "/docs/games/cs2/"), ("category", "/docs/start/")):
                        response = page.goto(base + prefix + route)
                        if width == 1440:
                            page.screenshot(path=str(output / f"{lang}-{name}-initial.png"), full_page=False)
                            (output / f"{lang}-{name}.html").write_text(page.content(), encoding="utf-8")
                        assert response and response.ok, (lang, route)
                        expect(page.locator("html")).to_have_attribute("lang", lang)
                        expect(page.locator(".language-switcher .current-lang")).to_have_attribute("lang", lang)
                        expect(page.locator(".language-switcher .lang-link")).to_have_attribute("href", "/trionix-gaming" + opposite + route)
                        expect(page.locator(".site-nav a")).to_have_count(4)
                        assert page.locator(".site-nav a.active").count() == (0 if name == "home" else 1)
                        assert page.locator(".guide-search, #guide-filter, .page-outline").count() == 0
                        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (lang, route, width, page.evaluate("document.documentElement.scrollWidth"))
                        if name == "home":
                            expect(page.locator(".topic-directory a")).to_have_count(12)
                        if name == "library":
                            expect(page.locator(".guide-catalog-group")).to_have_count(12)
                            expect(page.locator(".doc-nav")).to_have_count(0)
                        if name == "category":
                            expect(page.locator(".article-body .guide-catalog-group")).to_have_count(1)
                            expect(page.locator(".article-body .guide-catalog-group li")).to_have_count(3)
                        if name in ("windows", "game", "category"):
                            menu = page.locator(".guide-menu")
                            expect(menu).to_have_count(1)
                            expect(menu.locator(".nav-group[open]")).to_have_count(1)
                            if width > 800:
                                assert page.locator(".doc-content").bounding_box()["x"] < page.locator(".doc-nav").bounding_box()["x"]
                                assert page.locator(".doc-content").bounding_box()["width"] > page.locator(".doc-nav").bounding_box()["width"]
                            else:
                                expect(menu).not_to_have_attribute("open", "")
                                menu.locator("summary").first.click()
                                expect(menu).to_have_attribute("open", "")
                            hrefs = menu.locator("a[href]").evaluate_all("(links) => links.map(a => a.getAttribute('href'))")
                            assert len(hrefs) == len(set(hrefs)), (lang, route, "duplicate sidebar URLs")
                        if width in (1440, 390) and name in ("home", "library", "windows"):
                            page.screenshot(path=str(output / f"{lang}-{name}-{width}.png"), full_page=False)
                        if name == "windows":
                            page.locator(".language-switcher .lang-link").click()
                            expect(page).to_have_url(base + opposite + route)
                    print(f"PASS: {lang}, {width}px")
                page.close()
            browser.close()
            assert not errors, errors
            print("Browser checks passed: 40 page/viewport combinations and language navigation.")
    finally:
        server.shutdown()
