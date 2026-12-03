# Haroon's testing work (f243084)

**Module:** Blog posts (create, view, edit, delete)
**GitHub:** `haroonnoor1`

## What I tested

| Layer | File | Tests | What it covers |
| --- | --- | --- | --- |
| pytest | `tests/pytest/test_post_lookup_haroon.py` | 5 | `get_post` with a mocked database: the author's own post, missing ids (0 and 246), another user's post (403), lookup without the author check |
| pytest | `tests/pytest/test_posts_haroon.py` | 13 | Guests redirected from create/update/delete, index shows posts and author, title required on create and update, empty body allowed, update saves changes, non-author gets 403, missing post gets 404, delete removes the post, delete rejects GET (405) |
| Selenium | `tests/selenium/test_selenium_posts_haroon.py` | 9 | Publish → edit → delete workflow, author line, empty body, empty title blocked by the browser, edit form prefilled, deleting one post keeps the others, cancelling the delete dialog, Edit link only for the author, guests cannot create posts |
| Suite | `tests/suites/suites_posts_haroon.py` | 27 | Runs all three files above together |

## Framework parts I own

- `tests/selenium/pages/posts_page_haroon.py`: `PostsPage` (blog index) and `PostEditor` (create, edit, delete forms)
- `seed_post` and `fetch_post` fixtures in `tests/conftest.py`
- `.github/workflows/tests.yml`: Chrome and Firefox browser matrix, failure screenshots
- `README.md`: combined coverage and CI documentation

## Run my tests

```powershell
.\.venv\Scripts\python.exe tests\suites\suites_posts_haroon.py
.\.venv\Scripts\python.exe tests\suites\suites_posts_haroon.py -m ui
.\.venv\Scripts\python.exe tests\suites\suites_posts_haroon.py --browser edge --headed
```

## Branches

`haroon/f243084-tests` (first lookup and workflow tests) → `haroon-PYtests` → `haroon-Selenium` → `haroon-Suites` → `haroon-CI`, each merged into `main` through a pull request reviewed by Moiz.
