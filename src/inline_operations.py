from textnode import TextNode, TextType
import re

def split_nodes_delimiter(old_nodes: list [TextNode], delimiter: str, text_type: TextType)-> list [TextNode]:
    new_nodes: list[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.PLAIN_TEXT:
            new_nodes.append(node)
            continue

        parts = node.text.split(delimiter)

        if len(parts) % 2 == 0:
            raise ValueError(f"Invalid Markdown syntax: no closing delimiter '{delimiter}' found.")

        split_nodes = []
        for i in range(len(parts)):
            if parts[i] == "":
                continue
            if i % 2 == 0:
                split_nodes.append(TextNode(parts[i], TextType.PLAIN_TEXT))
            else:
                split_nodes.append(TextNode(parts[i], text_type))
        new_nodes.extend(split_nodes)

    return new_nodes


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    if not isinstance(text, str):
        return []
    pattern = r"!\[(.*?)\]\((.+?)\)"
    return re.findall(pattern, text)

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    if not isinstance(text, str):
        return []
    pattern = r"(?<!!)\[(.*?)\]\((.+?)\)"
    return re.findall(pattern, text)


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN_TEXT:
            new_nodes.append(node)
            continue
        
        original_text = node.text
        images = extract_markdown_images(original_text)
        
        if len(images) == 0:
            new_nodes.append(node)
            continue
            
        for image in images:
            alt_text = image[0]
            image_url = image[1]
            # Crucial: Include the "!" in the delimiter string
            sections = original_text.split(f"![{alt_text}]({image_url})", 1)
            
            if len(sections) != 2:
                raise ValueError("Invalid markdown, image section not found")
            
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.PLAIN_TEXT))
            
            new_nodes.append(TextNode(alt_text, TextType.IMAGES, image_url))
            
            original_text = sections[1]
            
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.PLAIN_TEXT))
            
    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN_TEXT:
            new_nodes.append(node)
            continue
        
        original_text = node.text
        links = extract_markdown_links(original_text)
        
        if len(links) == 0:
            new_nodes.append(node)
            continue
            
        for link in links:
            link_text = link[0]
            link_url = link[1]
            sections = original_text.split(f"[{link_text}]({link_url})", 1)
            
            if len(sections) != 2:
                raise ValueError("Invalid markdown, link section not found")
            
            # 1. Add the text before the link (if it's not empty)
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.PLAIN_TEXT))
            
            # 2. Add the link itself
            new_nodes.append(TextNode(link_text, TextType.LINKS, link_url))
            
            # 3. Update 'original_text' to be the remaining part for the next iteration
            original_text = sections[1]
            
        # 4. After the loop, add any remaining text after the last link
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.PLAIN_TEXT))
            
    return new_nodes

def text_to_textnodes(text: str) -> list[TextNode]:
    
    nodes = [TextNode(text, TextType.PLAIN_TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD_TEXT)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC_TEXT)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE_TEXT)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    
    return nodes