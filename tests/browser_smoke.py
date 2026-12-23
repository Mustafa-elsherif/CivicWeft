"""Run the local static demo at phone and desktop viewport sizes."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
import os
import shutil
from playwright.sync_api import sync_playwright


def exercise(page, width):
    errors = []
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.set_default_timeout(8000)
    page.goto(f'http://127.0.0.1:{http.server_port}/', wait_until='networkidle')
    assert not errors, errors
    assert page.evaluate('document.documentElement.scrollWidth') <= width
    assert '71.50%' in page.inner_text('#stats')
    assert page.locator("#chart text").first.evaluate("(node) => node.getBBox().x >= 0")
    assert page.locator('#citations a').count()==2
    page.click('#lang')
    assert page.locator('html').get_attribute('dir')=='ltr'
    page.fill('#q','Egypt internet 2024')
    page.click('#go')
    assert '74.65%' in page.inner_text('#stats')
    page.fill('#q','internet price Egypt 2024')
    page.click('#go')
    assert page.is_hidden('#plot')
    page.select_option('#second','SDN')
    page.select_option('#year','latest')
    page.click('#compare')
    assert '2017' in page.inner_text('#stats')
    page.select_option('#cases','6')
    assert 'skipped' in page.inner_text('#text')
    assert page.evaluate('document.documentElement.scrollWidth') <= width
    assert not errors, errors


if __name__ == '__main__':
    host = partial(SimpleHTTPRequestHandler, directory='web')
    with ThreadingHTTPServer(('127.0.0.1', 0), host) as http:
        Thread(target=http.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(executable_path=os.getenv('CHROME_BIN') or shutil.which('google-chrome'))
                for width, height in [(390, 844), (1366, 900)]:
                    page = browser.new_page(viewport={'width': width, 'height': height})
                    exercise(page, width)
                    page.close()
                    print(f'Passed {width} × {height}')
                browser.close()
        finally:
            http.shutdown()
