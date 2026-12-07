import unittest
from app import get_message


class TestApp(unittest.TestCase):
    def test_message(self):
        self.assertEqual(get_message(), "Hello v1")


if __name__ == "__main__":
    unittest.main()