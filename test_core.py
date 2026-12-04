import unittest
from core import analyze_patch

class TestDiffStats(unittest.TestCase):
    def test_patch_risk(self):
        patch = "--- a/app/auth_guard.py\n+++ b/app/auth_guard.py\n+check()\n-skip()"
        res = analyze_patch(patch)
        self.assertEqual(res["files_changed"], 1)
        self.assertEqual(res["insertions"], 1)
        self.assertEqual(res["review_risk"], "HIGH")

if __name__ == "__main__":
    unittest.main()
