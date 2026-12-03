"""Run the authentication and database module suite: every pytest and Selenium test for it.

Owner: Moiz (f243042)

Run from the project folder. Extra pytest options are passed through:
    python tests/suites/suites_auth_moiz.py
    python tests/suites/suites_auth_moiz.py -m unit
    python tests/suites/suites_auth_moiz.py --browser edge --headed
"""

import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SUITE = (
    "tests/pytest/test_auth_moiz.py",
    "tests/pytest/test_database_moiz.py",
    "tests/selenium/test_selenium_auth_moiz.py",
)


def main(extra_args):
    paths = [str(PROJECT_ROOT / path) for path in SUITE]
    return pytest.main([*paths, *extra_args])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
