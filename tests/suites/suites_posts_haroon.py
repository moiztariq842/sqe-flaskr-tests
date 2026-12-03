"""Run the blog posts module suite: every pytest and Selenium test for it.

Owner: Haroon (f243084)

Run from the project folder. Extra pytest options are passed through:
    python tests/suites/suites_posts_haroon.py
    python tests/suites/suites_posts_haroon.py -m unit
    python tests/suites/suites_posts_haroon.py --browser edge --headed
"""

import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SUITE = (
    "tests/pytest/test_post_lookup_haroon.py",
    "tests/pytest/test_posts_haroon.py",
    "tests/selenium/test_selenium_posts_haroon.py",
)


def main(extra_args):
    paths = [str(PROJECT_ROOT / path) for path in SUITE]
    return pytest.main([*paths, *extra_args])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
