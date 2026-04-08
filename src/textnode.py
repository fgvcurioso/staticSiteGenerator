from enum import Enum
from typing import Optional

class TextType(Enum):
    PLAIN_TEXT = "Plain text"
    BOLD_TEXT = "Bold text"
    ITALIC_TEXT = "Italic text"
    CODE_TEXT = "Code"
    LINKS = "Links"
    IMAGES = "Images"

class TextNode:
    def __init__(self, text: str, text_type: TextType, url: Optional[str]  = None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url    

    def __eq__(self, other) -> bool:
        if not isinstance(other, TextNode):
            return False
        return (
            self.text == other.text and 
            self.text_type == other.text_type and 
            self.url == other.url
        )
    
    def __repr__(self):
        return f"TextNode({self.text!r}, {self.text_type}, {self.url!r})"
