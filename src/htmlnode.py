class HTMLNode:
    """
    Base HTMLNode Class for Static Site Generator
    Attributes
    ----------
    tag : str
        A string representing the HTML tag name (e.g. "p", "a", "h1", etc.)
    value: str
        A string representing the value of the HTML tag (e.g. the text inside a paragraph)
    children: dict of HTMLNode
        A list of HTMLNode objects representing the children of this node
    props:
        A dictionary of key-value pairs representing the attributes of the HTML tag. For example, a link (<a> tag) might have {"href": "https://www.google.com"}
    Methods
    -------
    to_html():
        Not implemented. Will be overwritten by the inheriting class.
    props_to_html():
        Returns the value of the props member as a String.
    """

    def __init__(self, tag=None, value=None, children=None, props=None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if self.props is None:
            return ""
        output = ""
        for key, value in self.props.items():
            output += f' {key}="{value}"'
        return output

    def __eq__(self, other) -> bool:
        return (
            self.tag == other.tag
            and self.value == other.value
            and self.children == other.children
            and self.props == other.props
        )

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"


class LeafNode(HTMLNode):
    """
    LeafNode Class for Static Site Generator used to generate Leafnodes
    Attributes
    ----------
    tag : str
        A string representing the HTML tag name (e.g. "p", "a", "h1", etc.)
    value: str
        A string representing the value of the HTML tag (e.g. the text inside a paragraph).
        A missing Tag(None) returns the value as raw text.
    props:
        A dictionary of key-value pairs representing the attributes of the HTML tag. For example, a link (<a> tag) might have {"href": "https://www.google.com"}
    Methods
    -------
    to_html():
        Returns the HTML repersentation of the leaf node as a string.
    """

    def __init__(self, tag: str, value: str, props=None) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None or self.value == "":
            raise ValueError("All Leaf Nodes must have a value")
        if self.tag is None or self.tag == "":
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, {self.props})"


class ParentNode(HTMLNode):
    """
    Parent Class for Static Site Generator used to generate html compliant parent nodes.
    ----------
    tag : str
        A string representing the HTML tag name (e.g. "p", "a", "h1", etc.)
    children: dict of HTMLNode
        A list of HTMLNode objects representing the children of this node
    props:
        A dictionary of key-value pairs representing the attributes of the HTML tag. For example, a link (<a> tag) might have {"href": "https://www.google.com"}
    Methods
    -------
    to_html():
        Returns the HTML repersentation of the leaf node as a string.
    """

    def __init__(self, tag: str, children=dict(), props=None) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None or self.tag == "":
            raise ValueError("Parent Node needs to have a Tag")
        if self.children is None or self.children == {}:
            raise ValueError("Parent Node needs to have children")
        html = f"<{self.tag}{self.props_to_html()}>"
        for leaf in self.children:
            html += leaf.to_html()
        html += f"</{self.tag}>"
        return html

    def __repr__(self):
        return f"ParentNode({self.tag}, children: {self.children}, {self.props})"
