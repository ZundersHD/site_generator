

class HTMLNode:
    def __init__(self, tag: str | None = None, value: str | None = None, children: list["HTMLNode"] | None = None, props: dict[str, str] | None = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    
    def to_html(self):
        raise NotImplementedError()
    
    def props_to_html(self) -> str:
        if self.props is None:
            return ""
        out: str = ""
        for prop in self.props:
            out = f"{out} {prop}=\"{self.props[prop]}\""
        return out
    
    def __repr__(self) -> str:
        return f"Tag: {self.tag}, Value: {self.value}, Children: {self.children}, Props: {self.props_to_html()}"

class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict[str, str] | None = None) -> None:
        super().__init__(tag, value, None, props)
    
    def to_html(self) -> str:
        if self.value == "":
            raise ValueError()
        if self.tag is None:
            return f"{self.value}"
        return f"<{self.tag}>{self.value}</{self.tag}>"
    
    def __repr__(self) -> str:
        return f"Tag: {self.tag}, Value: {self.value}, Props: {self.props_to_html()}"

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list[HTMLNode], props: dict[str, str] | None = None) -> None:
        super().__init__(tag, None, children, props)
    
    def to_html(self):
        if self.tag == "":
            raise ValueError()
        if self.children is [] or self.children is None:
            raise ValueError("ParentNode needs children defined")
        value = ""
        for child in self.children:
            value = value + child.to_html()
        return f"<{self.tag}>{value}</{self.tag}>"
