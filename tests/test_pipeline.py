import unittest

from textcli.pipeline import TextProcessor

class TestPipeline(unittest.TestCase):

    def test_empty_pipeline(self):
        processor = TextProcessor()
        self.assertEqual(processor.process("Привет"), "Привет")

    def test_pipeline_with_transformer(self):
        processor = TextProcessor()
        processor.add(lambda text: text.upper())

        self.assertEqual(processor.process("привет"), "ПРИВЕТ")

if __name__ == "__main__":
    unittest.main()