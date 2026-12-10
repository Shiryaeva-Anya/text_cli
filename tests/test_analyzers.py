import unittest

from textcli.analyzers import TextAnalyzer

class TestAnalyzer(unittest.TestCase):

    def test_analyzer_creation(self):
        analyzer = TextAnalyzer("Привет мир")
        self.assertEqual(analyzer.data, "Привет мир")

    def test_analyzer_statistics(self):
        analyzer = TextAnalyzer("Привет мир")
        stats = analyzer.statistics()

        self.assertEqual(stats["words"], 2)
        self.assertEqual(stats["characters"], 10)

if __name__ == "__main__":
    unittest.main()