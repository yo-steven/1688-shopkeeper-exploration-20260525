import os
import unittest

class TestLicense(unittest.TestCase):
    def test_license_exists(self):
        self.assertTrue(os.path.exists("LICENSE"), "LICENSE file missing")

    def test_license_content(self):
        with open("LICENSE", "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("MIT License", content)
        self.assertIn("Permission is hereby granted", content)
        self.assertIn("THE SOFTWARE IS PROVIDED \"AS IS\"", content)

if __name__ == "__main__":
    unittest.main()
