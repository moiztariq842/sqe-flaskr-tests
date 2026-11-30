from threading import Thread

import pytest
from flaskr import create_app
from flaskr.db import get_db, init_db
from selenium import webdriver
from werkzeug.security import generate_password_hash
from werkzeug.serving import make_server


@pytest.fixture
def app(tmp_path):
    return create_app(
        {"TESTING": True, "DATABASE": str(tmp_path / "flaskr.sqlite")}
    )


@pytest.fixture
def database(app):
    with app.app_context():
        init_db()


@pytest.fixture
def seed_user(app, database):
    def create_user(username, password):
        with app.app_context():
            db = get_db()
            db.execute(
                "INSERT INTO user (username, password) VALUES (?, ?)",
                (username, generate_password_hash(password)),
            )
            db.commit()

    return create_user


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
