import os
import threading
import pytest
from http.server import ThreadingHTTPServer
from demo_app.app import Handler

@pytest.fixture(scope='session')
def base_url():
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f'http://127.0.0.1:{server.server_port}'
    server.shutdown()
    server.server_close()
    thread.join()

@pytest.fixture
def driver():
    from selenium import webdriver
    options = webdriver.ChromeOptions()
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()

@pytest.fixture
def page():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.getenv('PLAYWRIGHT_CHROMIUM_PATH'))
        context = browser.new_context()
        yield context.new_page()
        context.close()
        browser.close()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == 'call' and report.failed and os.getenv('AI_ANALYSIS') == '1':
        from ai.failure_analyzer import analyze
        report.sections.append(('AI suggestion (unverified)', analyze(str(report.longrepr)[:3000])))
