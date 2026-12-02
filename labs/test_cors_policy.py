"""Offline lab: when a CORS response is actually risky.

Educational example written with AI assistance. No real site is involved.
"""
import unittest

TRUSTED = {"https://app.invalid"}


def respond_reflect_any(origin):
    """Unsafe: trusts whatever Origin the browser sends."""
    return {"Access-Control-Allow-Origin": origin, "Access-Control-Allow-Credentials": "true"}


def respond_suffix_check(origin):
    """Unsafe: a suffix check also accepts lookalike domains."""
    if origin.endswith("app.invalid"):
        return {"Access-Control-Allow-Origin": origin, "Access-Control-Allow-Credentials": "true"}
    return {}


def respond_allowlist(origin):
    """Safe: exact match against a fixed list."""
    if origin in TRUSTED:
        return {"Access-Control-Allow-Origin": origin, "Access-Control-Allow-Credentials": "true",
                "Vary": "Origin"}
    return {}


def respond_public_wildcard(origin):
    """Fine for public data: no credentials are allowed."""
    return {"Access-Control-Allow-Origin": "*"}


def attacker_can_read_credentialed_data(headers, attacker_origin):
    """True when a page on attacker_origin could read a logged-in user's response."""
    allow = headers.get("Access-Control-Allow-Origin")
    creds = headers.get("Access-Control-Allow-Credentials") == "true"
    # Browsers refuse a wildcard together with credentials, so "*" never counts.
    return creds and allow == attacker_origin


EVIL = "https://evil.invalid"
LOOKALIKE = "https://evilapp.invalid"


class CorsTests(unittest.TestCase):
    def test_reflecting_any_origin_with_credentials_is_risky(self):
        self.assertTrue(attacker_can_read_credentialed_data(respond_reflect_any(EVIL), EVIL))

    def test_suffix_check_accepts_lookalike(self):
        self.assertTrue(attacker_can_read_credentialed_data(respond_suffix_check(LOOKALIKE), LOOKALIKE))

    def test_allowlist_rejects_attacker_and_lookalike(self):
        for origin in (EVIL, LOOKALIKE, "null"):
            with self.subTest(origin=origin):
                self.assertFalse(attacker_can_read_credentialed_data(respond_allowlist(origin), origin))

    def test_allowlist_serves_trusted_origin(self):
        headers = respond_allowlist("https://app.invalid")
        self.assertEqual(headers["Access-Control-Allow-Origin"], "https://app.invalid")
        self.assertEqual(headers["Vary"], "Origin")

    def test_public_wildcard_is_not_a_finding(self):
        self.assertFalse(attacker_can_read_credentialed_data(respond_public_wildcard(EVIL), EVIL))

    def test_reflection_without_credentials_is_not_credentialed_read(self):
        headers = {"Access-Control-Allow-Origin": EVIL}
        self.assertFalse(attacker_can_read_credentialed_data(headers, EVIL))


if __name__ == "__main__":
    unittest.main()
