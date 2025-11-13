import unittest
from main import remove_special_characters


class TestRemoveSpecialCharacters(unittest.TestCase):
    def test_remove_special_characters(self):
        self.assertEqual(
            remove_special_characters("Hello!@#$ World%^&*()"), "Hello World"
        )
        self.assertEqual(
            remove_special_characters("123!@#$456"), "123456"
        )
        self.assertEqual(
            remove_special_characters("No special characters here."), "No special characters here"
        )
        self.assertEqual(
            remove_special_characters(""), ""
        )


if __name__ == "__main__":
    unittest.main()
