# Flaskr UI test automation

This software quality engineering project tests Flaskr, a Python and SQLite blog where users can register, sign in, publish posts, and edit or delete their own posts. The application comes from the Pallets Flask repository at release `3.1.3`, commit `22d924701a6ae2e4cd01e9a15bbaf3946094af65`. The local copy lives in `vendor/flaskr`. [Original application](https://github.com/pallets/flask/tree/22d924701a6ae2e4cd01e9a15bbaf3946094af65/examples/tutorial)

## Run the tests on Windows

From the project folder, run the full suite using the prepared virtual environment.

```powershell
.\.venv\Scripts\python.exe -m pytest
```

For a fresh checkout, use Python 3.12 and Google Chrome. Run the following in PowerShell. The first setup needs internet access to install the packages and obtain a matching ChromeDriver through Selenium Manager.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest
```

The suite is organized into Moiz's `f243042` and Haroon's `f243084` test folders. Each folder can run independently. To select unit or browser tests across both folders, use `-m unit` or `-m ui`.

```powershell
.\.venv\Scripts\python.exe -m pytest tests/f243042
.\.venv\Scripts\python.exe -m pytest tests/f243084
```

Each browser test starts a local server on an available loopback port, initializes a temporary SQLite database, and opens a fresh headless Chrome session. The fixtures close the server and browser when the test ends.

## Coverage

| Folder | Unit tests | Selenium tests |
| --- | --- | --- |
| `tests/f243042` | 2 cases for guest redirection and signed-in access with route arguments. | 3 cases for registration through logout, duplicate registration, and incorrect password feedback. |
| `tests/f243084` | 5 cases for post lookup by the author, missing IDs (zero and a positive ID), ownership mismatch, and lookup with author checking disabled. | 1 workflow covering publishing, editing, and deleting a post, with visible checks after every action. |

The `pages` package holds Selenium locators, explicit waits, and page interactions. Keep assertions in the test modules. The tests reuse the app, database, browser, and server fixtures in `tests/conftest.py`.

The suite has 11 cases, with seven unit cases and four Selenium scenarios.

## Open the blog manually

Initialize the demo database once for a new installation. The initialization command clears any previous demo data. Automated tests use their own databases.

```powershell
.\.venv\Scripts\python.exe -m flask --app flaskr init-db
.\.venv\Scripts\python.exe -m flask --app flaskr run
```

Open [the local blog](http://127.0.0.1:5000/) and register a user. Press Ctrl+C in the terminal to stop the server.

## GitHub workflow

The local workflow runs `python -m pytest` on Ubuntu with Python 3.12 and headless Chrome for pushes and pull requests. Once the project is published, a merge into `main` triggers the push check. [Assignment repository](https://github.com/moiztariq842/sqe-flaskr-tests)

When both members join the repository, create GitHub Issues for each member's test cases and the shared setup. Use issue branches, link each pull request to its issue, and have the other member review before merging.
