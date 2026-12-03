"""Fixtures for the Selenium layer: a live server, the browser and sign-in."""

from pathlib import Path
from threading import Thread

import pytest
from selenium import webdriver
from werkzeug.serving import make_server

from pages.auth_page_moiz import AccountPage

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCREENSHOT_DIR = PROJECT_ROOT / "artifacts" / "screenshots"


@pytest.fixture
def live_server(app, database):
    server = make_server("127.0.0.1", 0, app, threaded=True)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        thread.join()
        server.server_close()


def build_driver(name, headed):
    if name == "chrome":
        options = webdriver.ChromeOptions()
        if not headed:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        return webdriver.Chrome(options=options)
    if name == "edge":
        options = webdriver.EdgeOptions()
        if not headed:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        return webdriver.Edge(options=options)
    if name == "firefox":
        options = webdriver.FirefoxOptions()
        if not headed:
            options.add_argument("-headless")
        browser = webdriver.Firefox(options=options)
        browser.set_window_size(1280, 900)
        return browser
    raise pytest.UsageError(f"Unsupported browser: {name}")


@pytest.fixture
def driver(request):
    browser = build_driver(
        request.config.getoption("--browser"), request.config.getoption("--headed")
    )
    try:
        yield browser
    finally:
        report = getattr(request.node, "rep_call", None)
        if report is not None and report.failed:
            SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
            browser.save_screenshot(str(SCREENSHOT_DIR / f"{request.node.name}.png"))
        browser.quit()


@pytest.fixture
def signed_in(driver, live_server, seed_user):
    """Create a user, log in through the UI and return the user's details."""
    username, password = "signed-in-writer", "writer-password"
    user_id = seed_user(username, password)
    AccountPage(driver, live_server).log_in(username, password)
    return {"id": user_id, "username": username, "password": password}


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    setattr(item, f"rep_{report.when}", report)
    return report
