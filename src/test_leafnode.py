import unittest

from leafnode import LeafNode

class TestHtmlNode(unittest.TestCase):
    def test_eq(self):
        leaf_1 = LeafNode("p","This is a paragraph of text.")
        leaf_2 = LeafNode("p","This is a paragraph of text.")
        self.assertEqual(leaf_1, leaf_2)

    def test_paragrah(self):
        leaf_node = LeafNode("p", "This is a paragraph of text.")
        self.assertEqual(leaf_node.to_html(), "<p>This is a paragraph of text.</p>")

    def test_link(self):
        leaf_node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(leaf_node.to_html(),'<a href="https://www.google.com">Click me!</a>')

    def test_repr(self):
        leaf_node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            repr(leaf_node), 
            "LeafNode('a', 'Click me!', {'href': 'https://www.google.com'})"
        )
        
    def test_to_html_with_empty_string(self):
        # This is what an image with no alt-text looks like
        node = LeafNode("img", "", {"src": "cat.png"})
        # Should NOT raise ValueError
        self.assertEqual(node.to_html(), '<img src="cat.png"></img>')

    def test_to_html_with_none_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError) as cm:
            node.to_html()
        # Verifies the specific error message we defined
        self.assertEqual(str(cm.exception), "All leaf nodes must have a value")