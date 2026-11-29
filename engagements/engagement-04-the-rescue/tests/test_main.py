import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.main import summarise  # noqa: E402


class TestEngagement4Skeleton(unittest.TestCase):
    def test_summary(self):
        s = summarise()
        self.assertEqual(s["engagement"], 4)
        self.assertEqual(s["status"], "skeleton-ready")


if __name__ == "__main__":
    unittest.main()
