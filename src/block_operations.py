import re
from enum import Enum
from htmlnode import *
from parentnode import *
from inline_operations import text_to_textnodes
from text_node_to_html_node import *



class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block: str) -> BlockType:
    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE

    lines = block.splitlines()
    if block.startswith((">")):
        for line in lines:
            if not line.startswith((">")):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE

    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        
        return BlockType.UNORDERED_LIST

    if block.startswith("1. "):
        i = 1
        is_olist = True
        for line in lines:
            expected_start = f"{i}. "
            if not line.startswith(expected_start):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH
     


def markdown_to_blocks(markdown: str) -> list[str]:
    # 1. Split by double newlines
    raw_blocks = markdown.split("\n\n")
    filtered_blocks = []
    
    for block in raw_blocks:
        block = block.strip()
        if block == "":
            continue
        lines = block.split("\n")
        stripped_lines = [line.strip() for line in lines]
        final_block = "\n".join(stripped_lines)
        filtered_blocks.append(final_block)
    return filtered_blocks

def markdown_to_html_node(markdown: str):
    blocks_from_markdown = markdown_to_blocks(markdown)
    block_nodes = []

    for block in blocks_from_markdown:
        match block_to_block_type(block):
            case BlockType.PARAGRAPH:
                content = " ".join(block.split("\n"))
                block_nodes.append(ParentNode("p", text_to_children(content)))
            case BlockType.HEADING:
                # 1-6 '#' followed by a space
                level = 0
                for char in block:
                    if char == '#':
                        level += 1
                    else:
                        break
                # Slice: skip hashes and the mandatory space
                content = block[level + 1:]
                block_nodes.append(ParentNode(f"h{level}", text_to_children(content)))

            case BlockType.CODE:
                # Strip leading ```\n and trailing ```
                # [4:-3] assumes exactly ```\n at start and \n``` or ``` at end
                content = block[4:-3]
                # Code blocks usually wrap <code> inside <pre>
                code_node = ParentNode("code", text_to_children(content))
                block_nodes.append(ParentNode("pre", [code_node]))

            case BlockType.QUOTE:
                # Every line starts with >. Strip it and join with spaces.
                lines = block.split("\n")
                new_lines = [line.lstrip(">").strip() for line in lines]
                content = " ".join(new_lines)
                block_nodes.append(ParentNode("blockquote", text_to_children(content)))

            case BlockType.UNORDERED_LIST:
                # Every line starts with "- "
                lines = block.split("\n")
                li_nodes = [ParentNode("li", text_to_children(line[2:])) for line in lines]
                block_nodes.append(ParentNode("ul", li_nodes))

            case BlockType.ORDERED_LIST:
                # Every line starts with "i. "
                lines = block.split("\n")
                li_nodes = []
                for line in lines:
                    # Find the space after the dot to get the start of the text
                    space_index = line.find(" ")
                    content = line[space_index + 1:]
                    li_nodes.append(ParentNode("li", text_to_children(content)))
                block_nodes.append(ParentNode("ol", li_nodes))
        
    return ParentNode("div", block_nodes)

def text_to_children(text: str) -> list[HTMLNode]:
    """Helper to convert raw text into a list of LeafNodes via the inline pipeline."""
    text_nodes = text_to_textnodes(text)
    children = []
    for tn in text_nodes:
        children.append(text_node_to_html_node(tn))
    return children
