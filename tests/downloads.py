"""Run after configure.py with Playwright, Chromium and Pillow installed."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from shutil import which
from threading import Thread

from PIL import Image
from playwright.sync_api import sync_playwright

SITE = Path(__file__).resolve().parents[1] / "publish"


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check(page, url, tool, mobile):
    page.goto(f"{url}/{tool}/")
    sample = "sunset.heic" if tool == "heic-to-jpg" else "pixmint.png"
    page.set_input_files("#file", SITE / sample)
    action = "tap" if mobile else "click"
    create = page.locator("#go")
    create.wait_for()
    page.wait_for_timeout(500)
    create.evaluate("el => el.scrollIntoView({block: 'center', behavior: 'instant'})")
    before = create.bounding_box()
    getattr(create, action)()
    link = page.locator("#result > a[download]").first
    link.wait_for()
    assert create.is_hidden()
    box = link.bounding_box()
    for key in ("x", "y", "width"):
        assert abs(before[key] - box[key]) < 2, (before, box)
    assert box["height"] >= 44 and box["x"] >= 0
    assert box["x"] + box["width"] <= page.viewport_size["width"]
    assert page.locator("#result button").first.bounding_box()["y"] > box["y"] + box["height"]
    with page.expect_download() as event:
        getattr(link, action)()
    file = event.value
    path = file.path()
    with Image.open(path) as image:
        image.load()
        assert image.format == link.inner_text().split()[-1].upper()
        assert Image.registered_extensions()[Path(file.suggested_filename).suffix] == image.format
        assert f"{image.width} × {image.height} px" in page.inner_text("#result")
    if page.locator("#kb").count():
        assert path.stat().st_size <= int(page.input_value("#kb")) * 1000
    page.set_input_files("#file", SITE / sample)
    create.wait_for()
    assert link.count() == 0
    return path.stat().st_size


def main():
    tools = sorted(p.parent.name for p in SITE.glob("*/index.html")
                   if "/app.js" in p.read_text(encoding="utf8"))
    assert len(tools) == 33, tools
    failures = []
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(SITE))) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=which("chromium"))
        for mobile in (True, False):
            device = "mobile" if mobile else "desktop"
            options = pw.devices["Pixel 5"] if mobile else {"viewport": {"width": 1366, "height": 768}}
            page = browser.new_page(**options)
            page.set_default_timeout(6000)
            for tool in tools:
                try:
                    size = check(page, f"http://127.0.0.1:{server.server_port}", tool, mobile)
                    print("PASS", device, tool, size)
                except Exception as error:
                    failures.append((device, tool))
                    print("FAIL", device, tool, repr(error)[:220])
            page.close()
        browser.close()
        server.shutdown()
    if failures:
        raise SystemExit(str(failures))


if __name__ == "__main__":
    main()
