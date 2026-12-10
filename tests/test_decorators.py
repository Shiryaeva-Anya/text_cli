import unittest

from textcli.decorators.tools import log_calls, count_calls

class TestDecorators(unittest.TestCase):

    def test_log_calls(self):
        @log_calls
        def greet():
            return "Привет"

        self.assertEqual(greet(), "Привет")

    def test_count_calls(self):
        @count_calls
        def add(a, b):
            return a + b

        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(4, 6), 10)

if __name__ == "__main__":
    unittest.main()