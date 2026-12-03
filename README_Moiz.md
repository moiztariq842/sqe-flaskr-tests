# Moiz's testing work (f243042)

**Module:** Authentication (register, log in, log out) and the database layer
**GitHub:** `moiztariq842`

## What I tested

| Layer | File | Tests | What it covers |
| --- | --- | --- | --- |
| pytest | `tests/pytest/test_auth_moiz.py` | 13 | `login_required` redirect and pass-through, missing username/password, 1-character credentials, password hashing, case-sensitive usernames, session after login, wrong username/password, empty credentials, logout |
| pytest | `tests/pytest/test_database_moiz.py` | 5 | One connection per app context, connection closed afterwards, rows by column name, the `init-db` command, the `/hello` route |
| Selenium | `tests/selenium/test_selenium_auth_moiz.py` | 7 | Register → log in → log out, duplicate username, wrong password, unknown username, empty password blocked by the browser, 1-character username, staying signed in across pages |
| Suite | `tests/suites/suites_auth_moiz.py` | 25 | Runs all three files above together |

## Shared framework I set up

- `tests/conftest.py`: app, database, test client, CLI runner, `seed_user`, `auth`, and the `--browser` / `--headed` options
- `tests/selenium/conftest.py`: live server, browser driver (Chrome, Edge, Firefox), `signed_in`, screenshot on failure
- `tests/selenium/pages/base_page.py`: shared waits, navigation bar, flash messages, form validation
- `tests/selenium/pages/auth_page_moiz.py`: `AccountPage` for the register and login forms
- `.github/workflows/tests.yml`: unit and Selenium jobs, test reports (first version)
- Issue and pull request templates

## Run my tests

```powershell
.\.venv\Scripts\python.exe tests\suites\suites_auth_moiz.py
.\.venv\Scripts\python.exe tests\suites\suites_auth_moiz.py -m unit
.\.venv\Scripts\python.exe tests\suites\suites_auth_moiz.py --browser edge --headed
```

## Branches

`moiz-PYtests` → `moiz-Selenium` → `moiz-Suites` → `moiz-CI`, each merged into `main` through a pull request reviewed by Haroon.
