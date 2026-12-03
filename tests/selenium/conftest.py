"""Fixtures for the Selenium layer: a live server and the browser."""

from threading import Thread

import pytest
from selenium import webdriver
from werkzeug.serving import make_server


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


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--window-size=1280,900")
    browser = webdriver.Chrome(options=options)
    try:
        yield browser
    finally:
        browser.quit()
