import unittest

from textnode import *
from inline_operations import *

class TestInlineOperations(unittest.TestCase):
    def test_italic(self):
        node = TextNode("This is text with _italic format_ it is nice", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC_TEXT)
        expected_new_nodes = [
            TextNode("This is text with ", TextType.PLAIN_TEXT),
            TextNode("italic format", TextType.ITALIC_TEXT),
            TextNode(" it is nice", TextType.PLAIN_TEXT)
        ] 
        self.assertEqual(new_nodes,expected_new_nodes)


    def test_bold(self):
        node = TextNode("** Bold text to start** plain to end", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD_TEXT)

        expected_new_nodes = [
            TextNode(" Bold text to start", TextType.BOLD_TEXT),
            TextNode(" plain to end", TextType.PLAIN_TEXT)
        ] 
        self.assertEqual(new_nodes,expected_new_nodes)

    def test_multiple_delimiters(self):
        node = TextNode("This the `first code` then some text, `more code``last code`", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE_TEXT)
        expected_new_nodes = [
            TextNode("This the ", TextType.PLAIN_TEXT),
            TextNode("first code", TextType.CODE_TEXT),
            TextNode(" then some text, ", TextType.PLAIN_TEXT),
            TextNode("more code", TextType.CODE_TEXT),
            TextNode("last code", TextType.CODE_TEXT)
        ] 
        self.assertEqual(new_nodes,expected_new_nodes)

    def test_non_delimiter_present(self):
        node = TextNode("This is just plain text no delimiter present", TextType.PLAIN_TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC_TEXT)
        expected_new_nodes = [
            TextNode("This is just plain text no delimiter present", TextType.PLAIN_TEXT)
        ] 
        self.assertEqual(new_nodes,expected_new_nodes)

    def test_non_closed_delimiter(self):
        node = TextNode("Here we _open italics but never closed", TextType.PLAIN_TEXT)
        delimiter = "_"
        with self.assertRaises(ValueError) as cm:
            new_nodes = split_nodes_delimiter([node], delimiter, TextType.ITALIC_TEXT)
        self.assertEqual(str(cm.exception), f"Invalid Markdown syntax: no closing delimiter '{delimiter}' found.")

    def test_image_extract_two_images(self):
        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        output = extract_markdown_images(text)
        expected = [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")]
        self.assertEqual(output, expected)

    def test_image_extract_missing_alt_text_delimiter(self):
        text = "This is text with a !(https://i.imgur.com/aKaOqIh.gif)"
        output = extract_markdown_images(text)
        expected = []
        self.assertEqual(output, expected)

    def test_image_extract_missing_alt_text_content(self):
        text = "This is text with a ![](https://i.imgur.com/aKaOqIh.gif)"
        output = extract_markdown_images(text)
        expected = [("", "https://i.imgur.com/aKaOqIh.gif")]
        self.assertEqual(output, expected)

    def test_image_extract_missing_source(self):
        text = "This is text with a ![rick roll]"
        output = extract_markdown_images(text)
        expected = []
        self.assertEqual(output, expected)

    def test_image_extract_missing_source(self): 
        text = "This is text with a ![rick roll]()"
        output = extract_markdown_images(text)
        expected = []
        self.assertEqual(output, expected)

    def test_image_extract_just_text(self):
        text = "This is text with a no image sources"
        output = extract_markdown_images(text)
        expected = []
        self.assertEqual(output, expected)

    def test_image_extract_empty_text(self):
        text = ""
        output = extract_markdown_images(text)
        expected = []
        self.assertEqual(output, expected)

    def test_image_extract_wrong_type(self):  
        text = 4
        output = extract_markdown_images(text)
        expected = []
        self.assertEqual(output, expected)
       

    def test_link_extract_one_link(self):
        text = "This is text with a link [the search engine](https://www.google.com) and [the video host](https://www.youtube.com/)"
        output = extract_markdown_links(text)
        expected = [("the search engine", "https://www.google.com"), ("the video host", "https://www.youtube.com/")]
        self.assertEqual(output, expected)

    
    def test_link_extract_missing_alt_text_delimiter(self):
        text = "This is text with a link (https://www.google.com)"
        output = extract_markdown_links(text)
        expected = []
        self.assertEqual(output, expected)

    def test_link_extract_missing_alt_text_content(self):
        text = "This is text with a link [](https://www.google.com)"
        output = extract_markdown_links(text)
        expected = [("", "https://www.google.com")]
        self.assertEqual(output, expected)

    def test_link_extract_missing_link(self):
        text = "This is text with a link [the search engine]"
        output = extract_markdown_links(text)
        expected = []
        self.assertEqual(output, expected)

    def test_link_extract_missing_link_content(self): 
        text = "This is text with a link [the search engine]()"
        output = extract_markdown_links(text)
        expected = []
        self.assertEqual(output, expected)

    def test_link_extract_just_text(self):
        text = "This is text with a no links"
        output = extract_markdown_links(text)
        expected = []
        self.assertEqual(output, expected)

    def test_link_extract_empty_text(self):
        text = ""
        output = extract_markdown_links(text)
        expected = []
        self.assertEqual(output, expected)

    def test_link_extract_wrong_type(self):  
        text = 4
        output = extract_markdown_links(text)
        expected = []
        self.assertEqual(output, expected)

    def test_split_images(self):
        node = TextNode(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
        TextType.PLAIN_TEXT,)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
        [
            TextNode("This is text with an ", TextType.PLAIN_TEXT),
            TextNode("image", TextType.IMAGES, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.PLAIN_TEXT),
            TextNode(
                "second image", TextType.IMAGES, "https://i.imgur.com/3elNhQu.png"
            ),
        ],
        new_nodes,
    )

    def test_split_images_only_text(self):
        node = TextNode("This is text with  no images (try to include) [weird format] but no image at all",TextType.PLAIN_TEXT,)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
        [
            TextNode("This is text with  no images (try to include) [weird format] but no image at all", TextType.PLAIN_TEXT),
        ],
        new_nodes,
    )

    def test_split_images_empty_text(self):
        node = TextNode("",TextType.PLAIN_TEXT,)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
        [
            TextNode("", TextType.PLAIN_TEXT),
        ],
        new_nodes,
    )


    def test_split_images_bold_text(self):
        node = TextNode(" **Bold text**",TextType.BOLD_TEXT,)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
        [
            TextNode(" **Bold text**", TextType.BOLD_TEXT),
        ],
        new_nodes,
    )

    def test_split_images_double_marker(self):
        node = TextNode(
        "This is text with an !![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
        TextType.PLAIN_TEXT,)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
        [
            TextNode("This is text with an !", TextType.PLAIN_TEXT),
            TextNode("image", TextType.IMAGES, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.PLAIN_TEXT),
            TextNode(
                "second image", TextType.IMAGES, "https://i.imgur.com/3elNhQu.png"
            ),
        ],
        new_nodes,
    )

    def test_split_link(self):
        node = TextNode(
        "This is text with a link [to mysite](https://www.mysite.com) and [to youtube](https://www.youtube.com/@mychannel)",
        TextType.PLAIN_TEXT,)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
        [
            TextNode("This is text with a link ", TextType.PLAIN_TEXT),
            TextNode("to mysite", TextType.LINKS, "https://www.mysite.com"),
            TextNode(" and ", TextType.PLAIN_TEXT),
            TextNode(
                "to youtube", TextType.LINKS, "https://www.youtube.com/@mychannel"
            ),
        ],
        new_nodes,
    )

    def test_text_to_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://myblog.com)"
        new_nodes = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.PLAIN_TEXT),
            TextNode("text", TextType.BOLD_TEXT),
            TextNode(" with an ", TextType.PLAIN_TEXT),
            TextNode("italic", TextType.ITALIC_TEXT),
            TextNode(" word and a ", TextType.PLAIN_TEXT),
            TextNode("code block", TextType.CODE_TEXT),
            TextNode(" and an ", TextType.PLAIN_TEXT),
            TextNode("obi wan image", TextType.IMAGES, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.PLAIN_TEXT),
            TextNode("link", TextType.LINKS, "https://myblog.com"),
        ]

        self.assertListEqual(expected, new_nodes)

    def test_text_to_textnodes_dense_markdown(self):
        text = "_this is italic_`now we have code`**followed by bold text**[not real link](www.noreallink.ff)![not an image](https://i.imgur.com/qwerty)"
        new_nodes = text_to_textnodes(text)
        expected = [
            TextNode("this is italic", TextType.ITALIC_TEXT),
            TextNode("now we have code", TextType.CODE_TEXT),
            TextNode("followed by bold text", TextType.BOLD_TEXT),
            TextNode("not real link", TextType.LINKS, "www.noreallink.ff"),
            TextNode("not an image", TextType.IMAGES, "https://i.imgur.com/qwerty"),
        ]
        self.assertListEqual(expected, new_nodes)