import unittest

from htmlnode import HTMLNode


class TestHtmlNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode()
        node2 = HTMLNode()
        self.assertEqual(node, node2)

    def test_props_to_html_default(self):
        node = HTMLNode()
        self.assertEqual(node.props_to_html(),"")

    def test_props_to_html_none_dict(self):    
        node1 = HTMLNode(tag="p", value="Hello")
        self.assertEqual(node1.props_to_html(), "")
    
    def test_props_to_html_empty_dict(self):
        node2 = HTMLNode(tag="p", value="Hello", props={})
        self.assertEqual(node2.props_to_html(), "")

    def test_props_to_html_multiple(self):
        node = HTMLNode(
            tag="a", 
            props={"href": "https://google.com", "target": "_blank"}
        )
        expected = ' href="https://google.com" target="_blank"'
        self.assertEqual(node.props_to_html(), expected)

    def test_to_html_raises_error(self):
        node = HTMLNode(tag="div", value="content")
        with self.assertRaises(NotImplementedError):
            node.to_html()