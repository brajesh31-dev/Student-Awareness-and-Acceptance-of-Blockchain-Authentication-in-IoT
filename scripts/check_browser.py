"""Verify the fictional dashboard and exact release revision in Chromium."""
import argparse
import json
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen

from playwright.sync_api import expect, sync_playwright


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    base = args.url.rstrip("/") + "/"
    origin = urlsplit(base)
    with urlopen(urljoin(base, "build-info.json"), timeout=15) as response:
        info = json.load(response)
    if info != {"revision": args.revision, "scope": "fictional-only"}:
        raise SystemExit("Unexpected deployed revision or scope")
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for width, height in [(1440, 900), (390, 844)]:
            page = browser.new_page(viewport={"width": width, "height": height})
            errors = []
            foreign = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            def guard(route):
                request_url = urlsplit(route.request.url)
                if (request_url.scheme, request_url.netloc) != (origin.scheme, origin.netloc):
                    foreign.append(route.request.url)
                    route.abort()
                else:
                    route.continue_()
            page.route("**/*", guard)
            response = page.goto(base, wait_until="networkidle")
            assert response and response.ok
            expect(page.get_by_role("status")).to_have_text("Fictional results loaded. Showing mean.")
            expect(page.locator("#construct-table tbody tr")).to_have_count(5)
            expect(page.locator("#correlation-table tbody tr")).to_have_count(5)
            expect(page.locator("#htmt-table tbody tr")).to_have_count(10)
            expect(page.locator("#vif-table tbody tr")).to_have_count(4)
            expect(page.locator("#mediation-table tbody tr")).to_have_count(3)
            assert page.locator("#construct-table tbody tr").first.locator("td").nth(1).inner_text() == "64"
            metric = page.get_by_role("button", name="Standard deviation")
            metric.focus()
            page.keyboard.press("Enter")
            expect(metric).to_have_attribute("aria-pressed", "true")
            expect(page.get_by_role("status")).to_have_text("Fictional results loaded. Showing sd.")
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1")
            assert not errors, errors
            assert not foreign, foreign
            page.close()
            print(f"Verified fictional dashboard in Chromium at {width}x{height}.")
        browser.close()


if __name__ == "__main__":
    main()
