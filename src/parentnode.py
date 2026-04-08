from htmlnode import HTMLNode
from leafnode import LeafNode

class ParentNode(HTMLNode):
    def __init__(self,
     tag: str ,
     children: list[HTMLNode],
     props: dict[str, str]  | None = None
     )->None:
        if not isinstance(children, list):
            raise TypeError("Children must be a list of HTMLNode objects")
        super().__init__(tag, None, children, props)


    def to_html(self) -> str:
        if not self.tag:
            raise ValueError("The tag value is missing")
        if not self.children:
            raise ValueError("The children value is missing")

        content = "".join([child.to_html() for child in self.children])
        opening_tag = f"<{self.tag}{self.props_to_html()}>"
        closing_tag = f"</{self.tag}>"
        return f"{opening_tag}{content}{closing_tag}"

