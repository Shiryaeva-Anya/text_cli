import unittest

from textcli.factories import (
    create_replacer,
    create_prefix_adder,
    create_word_filter,
    create_pipeline,
)

class TestFactories(unittest.TestCase):

    def test_replacer(self):
        replace = create_replacer("старый", "новый")
        self.assertEqual(replace("старый город"), "новый город")

    def test_replacer_invalid_input(self):
        replace = create_replacer("старый", "новый")

        with self.assertRaises(TypeError):
            replace(123)

    def test_prefix_adder(self):
        add_prefix = create_prefix_adder("»> ")
        self.assertEqual(add_prefix("Привет"), "»> Привет")

    def test_prefix_adder_multiple_lines(self):
        add_prefix = create_prefix_adder("> ")
        self.assertEqual(
            add_prefix("Первая\n\nВторая"),
            "> Первая\n\n> Вторая",
        )

    def test_word_filter(self):
        filter_words = create_word_filter(4)
        self.assertEqual(
            filter_words("кот собака дом машина"),
            "собака машина",
        )

    def test_word_filter_invalid_length(self):
        with self.assertRaises(ValueError):
            create_word_filter(-1)

    def test_pipeline(self):
        pipeline = create_pipeline([
            create_prefix_adder("> "),
            create_replacer("старый", "новый"),
        ])

        self.assertEqual(
            pipeline("старый город"),
            "> новый город",
        )

    def test_pipeline_invalid_function(self):
        with self.assertRaises(TypeError):
            create_pipeline(["не функция"])

if __name__ == "__main__":
    unittest.main()