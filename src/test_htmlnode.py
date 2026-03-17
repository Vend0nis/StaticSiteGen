import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode("p", "Test text.")
        node2 = HTMLNode("p", "Test text.")
        self.assertEqual(node, node2)

    def test_neq_text(self):
        node = HTMLNode("p")
        node2 = HTMLNode("a")
        self.assertNotEqual(node, node2)

    def test_props_to_html(self):
        props = {
            "href": "https://www.google.com",
            "target": "_blank",
        }
        node = HTMLNode(props=props)
        self.assertEqual(
            ' href="https://www.google.com" target="_blank"', node.props_to_html()
        )


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_eq(self):
        node = LeafNode("p", "Test text.")
        node2 = LeafNode("p", "Test text.")
        self.assertEqual(node, node2)

    def test_neq_text(self):
        node = LeafNode("p", "Test123")
        node2 = LeafNode("a", "Test312")
        self.assertNotEqual(node, node2)

    def test_props_to_html(self):
        props = {
            "href": "https://www.google.com",
            "target": "_blank",
        }
        node = LeafNode("a", "A link to google", props=props)
        self.assertEqual(
            ' href="https://www.google.com" target="_blank"', node.props_to_html()
        )

    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")


class TestParrentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_nested_parents(self):
        leaf_node = LeafNode("span", "child")
        leaf_node2 = LeafNode("span", "child")
        child_node = ParentNode("div", [leaf_node, leaf_node2])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><div><span>child</span><span>child</span></div></div>",
        )


if __name__ == "__main__":
    unittest.main()
