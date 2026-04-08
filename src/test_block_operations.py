import unittest

from block_operations import *

class TestBlockOperations(unittest.TestCase):
    def test_general(self):
        md = """
            This is **bolded** paragraph

            This is another paragraph with _italic_ text and `code` here
            This is the same paragraph on a new line

            - This is a list
            - with items
            """
        blocks = markdown_to_blocks(md)
        expected = [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ]
        self.assertEqual(
            blocks,
            expected,
        )

    def test_multiple_newlines(self):
        mark_down = " This is block 1 \n\n\n\n\nThis is block 2 "
        blocks = markdown_to_blocks(mark_down)
        expected = [
            "This is block 1",
            "This is block 2",
        ]
        self.assertEqual(
            blocks,
            expected,
        )

    def test_multiple_spaces(self):
        mark_down = " This is block 1 \n\n     \n\nThis is block 2 "
        blocks = markdown_to_blocks(mark_down)
        expected = [
            "This is block 1",
            "This is block 2",
        ]
        self.assertEqual(
            blocks,
            expected,
        )

    def test_leading_trealing_junk(self):
        mark_down = " \n\n\n\n\nThis is block 1 \n\n This is block 2\n\n\n "
        blocks = markdown_to_blocks(mark_down)
        expected = [
            "This is block 1",
            "This is block 2",
        ]
        self.assertEqual(
            blocks,
            expected,
        )
    def test_markdown_to_blocks_dirty_indentation(self):
        mark_down = """
            Line 1
                Line 2 (indented)
            Line 3
        """
        expected = ["Line 1\nLine 2 (indented)\nLine 3"]
        blocks = markdown_to_blocks(mark_down)
        self.assertEqual(blocks, expected)

    def test_block_to_block_type_paragraph(self):
        text = "Hi, Im only a simple paragraph. As you can see there is no special characters implying other block type"
        block_type = block_to_block_type(text)
        expected = BlockType.PARAGRAPH
        self.assertEqual(block_type, expected)
    
    def test_block_to_block_type_heading(self):
        text = "# This is a  header"
        block_type = block_to_block_type(text)
        expected = BlockType.HEADING
        self.assertEqual(block_type, expected)

    def test_block_to_block_type_code(self):
        text = "```\nconst auto& = foo();```"
        block_type = block_to_block_type(text)
        expected = BlockType.CODE
        self.assertEqual(block_type, expected)
    
    def test_block_to_block_type_quote(self):
        text = "> First quote \n>Second quote"
        block_type = block_to_block_type(text)
        expected = BlockType.QUOTE
        self.assertEqual(block_type, expected)

    def test_block_to_block_type_unordered_list(self):
        text = "- First item of the list \n- Second item of the list"
        block_type = block_to_block_type(text)
        expected = BlockType.UNORDERED_LIST
        self.assertEqual(block_type, expected)

    def test_block_to_block_type_unordered_list_fail(self):
        text = "- First item of the list \n Second item of the list no dash"
        block_type = block_to_block_type(text)
        expected = BlockType.PARAGRAPH
        self.assertEqual(block_type, expected)

    def test_block_to_block_type_ordered_list(self):
        text = "1. First item of the list \n2. Second item of the list"
        block_type = block_to_block_type(text)
        expected = BlockType.ORDERED_LIST
        self.assertEqual(block_type, expected)

    def test_text_to_children(self):
        text = "This is **a bold text** and _ this is an italic text_ and `code`"
        children = text_to_children(text)
        
        self.assertEqual(len(children), 6)
        self.assertEqual(children[1].tag, "b")
        self.assertEqual(children[1].value, "a bold text")
        self.assertEqual(children[3].tag, "i")
        self.assertEqual(children[5].tag, "code")

    def test_markdown_to_html_node_simple_paragraph(self):
        mark_down = """
        This is **bolded** paragraph
        text in a p
        tag here

        This is another paragraph with _italic_ text and `code` here

        """

        node = markdown_to_html_node(mark_down)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_markdown_to_html_node_heading_and_list(self):
        md = """
        # El gran libro que no fue

        - Asuntos sin importancia 
        - Y otras cosas
        """
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected = "<div><h1>El gran libro que no fue</h1><ul><li>Asuntos sin importancia</li><li>Y otras cosas</li></ul></div>"
        self.assertEqual(html, expected)