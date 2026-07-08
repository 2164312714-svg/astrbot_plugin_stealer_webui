#!/usr/bin/env python3
import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parent


class SecurityDefaultsTest(unittest.TestCase):
    def test_code_defaults_to_loopback(self):
        main_source = (ROOT / "main.py").read_text(encoding="utf-8")
        server_source = (ROOT / "web_server.py").read_text(encoding="utf-8")

        self.assertIn('self.config.get("host", "127.0.0.1")', main_source)
        self.assertIn('host: str = "127.0.0.1"', server_source)

    def test_public_bind_requires_password(self):
        server_source = (ROOT / "web_server.py").read_text(encoding="utf-8")

        self.assertIn("_is_loopback_host", server_source)
        self.assertIn("公开监听地址必须设置 password", server_source)


if __name__ == "__main__":
    unittest.main()
