import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT)
        self.assertEqual(node, node2)
    def test_not_eq_1(self):
        node = TextNode("This is a text node", TextType.ITALIC_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT)
        self.assertNotEqual(node, node2)
    def test_not_eq_2(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is not a text node", TextType.BOLD_TEXT)
        self.assertNotEqual(node, node2)
    def test_url_none_eq(self):
        node = TextNode("Text", TextType.BOLD_TEXT, None)
        node2 = TextNode("Text", TextType.BOLD_TEXT, None)
        self.assertEqual(node, node2)
    def test_rep(self):
        node = TextNode("Testing repr", TextType.CODE_TEXT, "https://sample.org")
        self.assertEqual(
            repr(node), 
            "TextNode('Testing repr', TextType.CODE_TEXT, 'https://sample.org')"
        )
    def test_empty_text(self):
        node = TextNode("", TextType.IMAGES)
        node2 = TextNode("", TextType.IMAGES)
        self.assertEqual(node, node2)

    def test_case_sensitivity(self):
        node = TextNode("HELLO", TextType.PLAIN_TEXT)
        node2 = TextNode("hello", TextType.PLAIN_TEXT)
        self.assertNotEqual(node, node2)
    


if __name__ == "__main__":
    unittest.main()