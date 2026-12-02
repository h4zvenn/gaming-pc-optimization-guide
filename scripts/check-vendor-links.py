"""Check exact vendor links separately when documented HTTP 403 blocks CI.

A 403 is reported as unverified, not successful. All other HTTP or network
errors remain failures. Do not extend the exception to an entire domain.
"""
import argparse
import sys
import unittest
from unittest.mock import patch, MagicMock
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

URL = "https://www.msi.com/Landing/Afterburner"


def same_page(url):
    expected, actual = urlsplit(URL), urlsplit(url)
    return (actual.scheme == expected.scheme
            and actual.netloc == expected.netloc
            and actual.path.rstrip("/").lower() == expected.path.lower()
            and not actual.query)


def check():
    try:
        with urlopen(Request(URL, headers={"User-Agent": "Trionix-Gaming-LinkCheck/1.0"}),
                     timeout=30) as response:
            if not same_page(response.geturl()):
                print("::error::MSI download redirected to an unexpected page")
                return 1
            if 200 <= response.status < 300:
                print(f"Verified: {URL} (HTTP {response.status})")
                return 0
            print(f"::error::Unexpected status {response.status} for {URL}")
            return 1
    except HTTPError as exc:
        if exc.code == 403 and same_page(exc.geturl()):
            print(f"::warning::HTTP 403: vendor blocks automated access; link remains unverified by CI: {URL}")
            return 0
        print(f"::error::HTTP {exc.code}: {URL}")
        return 1
    except (URLError, TimeoutError, OSError) as exc:
        print(f"::error::Vendor link could not be checked: {exc}")
        return 1


class Checks(unittest.TestCase):
    @patch(__name__ + ".urlopen")
    def test_success(self, fetch):
        response = MagicMock(status=200)
        response.geturl.return_value = URL
        fetch.return_value.__enter__.return_value = response
        self.assertEqual(check(), 0)

    @patch(__name__ + ".urlopen")
    def test_known_403_only(self, fetch):
        fetch.side_effect = HTTPError(URL, 403, "Forbidden", {}, None)
        self.assertEqual(check(), 0)
        fetch.side_effect = HTTPError("https://www.msi.com/", 403, "Forbidden", {}, None)
        self.assertEqual(check(), 1)

    @patch(__name__ + ".urlopen")
    def test_other_errors(self, fetch):
        for status in (404, 410, 429, 500, 503):
            with self.subTest(status=status):
                fetch.side_effect = HTTPError(URL, status, "Error", {}, None)
                self.assertEqual(check(), 1)
        fetch.side_effect = URLError("connection failed")
        self.assertEqual(check(), 1)

    @patch(__name__ + ".urlopen")
    def test_unexpected_redirect(self, fetch):
        response = MagicMock(status=200)
        response.geturl.return_value = "https://www.msi.com/"
        fetch.return_value.__enter__.return_value = response
        self.assertEqual(check(), 1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        # Expected warning/error output in mocked tests is not a CI annotation.
        with patch("builtins.print"):
            result = unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Checks))
        sys.exit(0 if result.wasSuccessful() else 1)
    sys.exit(check())
