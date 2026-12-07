import unittest

from app import greet


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Welt"), "Hallo, Welt! Willkommen.")


if __name__ == "__main__":
    unittest.main()
