import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import AVAILABLE_CRYPTOS


class TestNanoSupport(unittest.TestCase):
    def test_nano_is_available(self):
        self.assertIn(('nano', 'Nano', 'XNO'), AVAILABLE_CRYPTOS.values())


if __name__ == "__main__":
    unittest.main()
