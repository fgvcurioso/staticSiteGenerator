from __future__ import annotations
class HTMLNode:
    def __init__(self, 
                tag: str | None = None,
                value: str | None = None,
                children: list[HTMLNode] | None = None,
                props: dict[str, str] | None = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children if children is not None else []
        self.props = props if props is not None else {}

    def to_html(self):
        raise NotImplementedError(" Method will be implemented")

    def props_to_html(self)->str:
        if not self.props:
            return ""
        prop_list = []
        for key,value in self.props.items():
            prop_list.append(f' {key}="{value}"')
        return "".join(prop_list)

    def __repr__(self)->str:
         return f"HTMLNode({self.tag!r}, {self.value!r}, {len(self.children)}, {self.props})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, HTMLNode):
            return False
        return (
            self.tag == other.tag and
            self.value == other.value and
            self.children == other.children and
            self.props == other.props
        )

    
