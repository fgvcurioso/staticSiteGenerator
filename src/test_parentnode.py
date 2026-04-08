import unittest

from parentnode import ParentNode
from leafnode import LeafNode

class TestParentNode(unittest.TestCase):
    def test_eq(self):
        parent_node_1 = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
             ],
         )
        parent_node_2 = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
             ],
         )
        self.assertEqual(parent_node_1, parent_node_2)

    def test_breadth(self):
        parent_node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
             ],
         )
        self.assertEqual(parent_node.to_html(), "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>")

    def test_breadth_mix(self):
        internal_text = LeafNode(None, "In this chapter we supposed to learn..")
        parent_node = ParentNode(
            "div",
            [
                LeafNode("h", "Chapter #1 Introduction"),
                ParentNode("p",[internal_text]),
                
             ],
         )
        expected_html = "<div><h>Chapter #1 Introduction</h><p>In this chapter we supposed to learn..</p></div>"
        self.assertEqual(parent_node.to_html(),expected_html)

    def test_depth(self):

        leaf_node = LeafNode("b", "Bold text")
        parent_node = ParentNode(
            "span",
            [
                leaf_node,
             ],
         )

        grand_parent_node = ParentNode(
            "div",
            [parent_node],
         )
        self.assertEqual(grand_parent_node.to_html(), "<div><span><b>Bold text</b></span></div>")

    def test_no_children_error(self):
        node = ParentNode("div", [])
        with self.assertRaises(ValueError) as cm:
            node.to_html()
        self.assertEqual(str(cm.exception), "The children value is missing")

    def test_no_tag_error(self):
        node = ParentNode(None, [LeafNode("b", "text")])
        with self.assertRaises(ValueError) as cm:
            node.to_html()
        self.assertEqual(str(cm.exception), "The tag value is missing")

    def test_deeply_nested_nodes(self):
        node = ParentNode("span", [LeafNode("i", "innermost")])
        for tag in ["div", "blockquote", "section", "main"]:
            node = ParentNode(tag, [node])
        
        expected = "<main><section><blockquote><div><span><i>innermost</i></span></div></blockquote></section></main>"
        self.assertEqual(node.to_html(), expected)

    def test_bad_child_in_construction(self):
        leaf_node = LeafNode("b", "text")
        
        with self.assertRaises(TypeError) as cm:
            node = ParentNode(None,  leaf_node)
        self.assertEqual(str(cm.exception), "Children must be a list of HTMLNode objects")