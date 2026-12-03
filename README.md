# Flaskr UI test automation

This software quality engineering project tests Flaskr, a Python and SQLite blog where users can register, sign in, publish posts, and edit or delete their own posts. The application comes from the Pallets Flask repository at release `3.1.3`, commit `22d924701a6ae2e4cd01e9a15bbaf3946094af65`. The local copy lives in `vendor/flaskr` and is not modified. [Original application](https://github.com/pallets/flask/tree/22d924701a6ae2e4cd01e9a15bbaf3946094af65/examples/tutorial)

**Tools:** Python, pytest, Selenium WebDriver, Git, GitHub (issues and pull requests), GitHub Actions.

## Team

| Member | Roll no. | GitHub | Module | Details |
| --- | --- | --- | --- | --- |
| Moiz | f243042 | `moiztariq842` | Authentication and database | [README_Moiz.md](README_Moiz.md) |
| Haroon | f243084 | `haroonnoor1` | Blog posts | [README_Haroon.md](README_Haroon.md) |

## Project structure

```text
tests/
  conftest.py                     Shared fixtures: app, database, client, seed data, browser options
  pytest/                         Unit tests (no browser)
    test_auth_moiz.py
    test_database_moiz.py
    test_post_lookup_haroon.py
    test_posts_haroon.py
  selenium/                       Browser tests
    conftest.py                   Live server, browser driver, sign-in, failure screenshots
    pages/                        Page Object Model
      base_page.py                Shared waits, navigation bar, flash messages
      auth_page_moiz.py           AccountPage: register and log in forms
      posts_page_haroon.py        PostsPage and PostEditor
    test_selenium_auth_moiz.py
    test_selenium_posts_haroon.py
  suites/                         One runner per module
    suites_auth_moiz.py
    suites_posts_haroon.py
vendor/flaskr/                    The application under test
.github/workflows/tests.yml       GitHub Actions CI
```

Page objects only find elements and perform actions; all assertions stay in the test files. File names end with the owner's name.

## Set up and run on Windows

Use Python 3.12 or newer and Google Chrome. The first run needs internet access to install the packages and download a matching browser driver through Selenium Manager.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest
```

| Command | What it runs |
| --- | --- |
| `python -m pytest tests/pytest` | All unit tests |
| `python -m pytest tests/selenium` | All Selenium tests |
| `python -m pytest -m unit` / `-m ui` | Unit or Selenium tests by marker |
| `python tests/suites/suites_auth_moiz.py` | Moiz's authentication module suite |
| `python tests/suites/suites_posts_haroon.py` | Haroon's blog posts module suite |
| `python -m pytest --browser edge` | Selenium tests in Edge (`chrome`, `edge` or `firefox`) |
| `python -m pytest -m ui --headed` | Show the browser window |

Each browser test starts Flaskr on a free `127.0.0.1` port with a fresh temporary SQLite database, then opens a new headless browser. The fixtures shut down the server and browser when the test ends. A failed Selenium test saves a screenshot to `artifacts/screenshots/`.

## Test coverage

| Module | Owner | pytest | Selenium | Total |
| --- | --- | --- | --- | --- |
| Authentication and database | Moiz | 18 | 7 | 25 |
| Blog posts | Haroon | 18 | 9 | 27 |
| **Total** | | **36** | **16** | **52** |

| Workflow | Positive | Negative | Boundary / error |
| --- | --- | --- | --- |
| Registration | New user registers | Duplicate username | Empty fields, 1-character username |
| Login / logout | Log in, log out | Wrong password, unknown user | Empty credentials |
| Create post | Post appears with its author | Guest is sent to login | Empty title blocked, empty body allowed |
| Edit post | Author updates post | Other user gets 403 | Empty title rejected, missing post 404 |
| Delete post | Confirmed delete removes post | Other user gets 403 | Cancelled confirm, GET returns 405 |

## Open the blog manually

```powershell
.\.venv\Scripts\python.exe -m flask --app flaskr init-db
.\.venv\Scripts\python.exe -m flask --app flaskr run
```

Open [the local blog](http://127.0.0.1:5000/) and register a user. Press Ctrl+C to stop the server. Automated tests use their own temporary databases.

## Continuous integration

`.github/workflows/tests.yml` runs on every push, every pull request, and manually from the Actions tab. Merging a pull request into `main` creates a push to `main`, so the full suite runs again after every merge.

- **Unit tests** job: `pytest -m unit`
- **Selenium tests** job: `pytest -m ui` in headless Chrome and headless Firefox
- Each job uploads a JUnit XML report and screenshots of failed Selenium tests.

## GitHub workflow

Each member works on one branch per test layer, named `<member>-<layer>`:

| Moiz | Haroon |
| --- | --- |
| `moiz-PYtests` | `haroon-PYtests` |
| `moiz-Selenium` | `haroon-Selenium` |
| `moiz-Suites` | `haroon-Suites` |
| `moiz-CI` | `haroon-CI` |

Every branch has a GitHub Issue assigned to its owner. The pull request links the issue (`Closes #N`), GitHub Actions must pass, and the other member reviews before merging into `main`.
