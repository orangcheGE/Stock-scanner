import unittest

from supabase_config import (
    describe_supabase_error,
    missing_supabase_settings,
    parse_supabase_config,
)

URL = "https://example.supabase.co"
KEY = "test-service-role-key"


class ParseSupabaseConfigTest(unittest.TestCase):
    def test_section_format(self):
        secrets = {"supabase": {"url": URL + "/", "service_role_key": KEY}}
        self.assertEqual(parse_supabase_config(secrets, {}), (URL, KEY))

    def test_flat_format(self):
        secrets = {"SUPABASE_URL": URL, "SUPABASE_SERVICE_ROLE_KEY": KEY}
        self.assertEqual(parse_supabase_config(secrets, {}), (URL, KEY))

    def test_flat_lowercase_and_key_alias(self):
        secrets = {"supabase_url": URL, "SUPABASE_KEY": KEY}
        self.assertEqual(parse_supabase_config(secrets, {}), (URL, KEY))

    def test_environment(self):
        environ = {"SUPABASE_URL": URL, "SUPABASE_SERVICE_ROLE_KEY": KEY}
        self.assertEqual(parse_supabase_config(None, environ), (URL, KEY))

    def test_mixed_section_and_flat(self):
        secrets = {"supabase": {"url": URL}, "SUPABASE_SERVICE_ROLE_KEY": KEY}
        self.assertEqual(parse_supabase_config(secrets, {}), (URL, KEY))

    def test_quotes_and_missing_scheme(self):
        secrets = {"SUPABASE_URL": '"example.supabase.co"', "SUPABASE_KEY": f'"{KEY}"'}
        self.assertEqual(parse_supabase_config(secrets, {}), (URL, KEY))

    def test_missing_returns_none_and_names(self):
        self.assertIsNone(parse_supabase_config({}, {}))
        self.assertEqual(len(missing_supabase_settings({}, {})), 2)
        self.assertEqual(
            len(missing_supabase_settings({"SUPABASE_URL": URL}, {})), 1
        )

    def test_error_message_hides_key(self):
        message = describe_supabase_error(401, f"bad key {KEY}", KEY)
        self.assertNotIn(KEY, message)
        self.assertIn("401", message)


if __name__ == "__main__":
    unittest.main()
