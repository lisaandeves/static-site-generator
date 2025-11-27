import unittest

from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_ineq1(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_ineq2(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node\n", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_ineq3(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD, url="")
        self.assertNotEqual(node, node2)

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html1(self):
        node = HTMLNode(props = {
                            "href": "https://www.google.com",
                            "target": "_blank",
                        })
        
        result = ' href="https://www.google.com" target="_blank"'
        self.assertEqual(node.props_to_html(), result)

    def test_props_to_html2(self):
        node = HTMLNode(props = {})
        result = ''
        self.assertEqual(node.props_to_html(), result)

    def test_props_to_html3(self):
        node = HTMLNode()
        result = ''
        self.assertEqual(node.props_to_html(), result)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        result = "<p>Hello, world!</p>"
        self.assertEqual(node.to_html(), result)

    def test_leaf_to_html_a(self):
        node = LeafNode("a",
                        "Hello, world!",
                        props = {
                            "href": "https://www.google.com",
                            "target": "_blank",
                        })
        result = '<a href="https://www.google.com" target="_blank">Hello, world!</a>'
        self.assertEqual(node.to_html(), result)

    def test_leaf_to_html_raw(self):
        node = LeafNode(None, "Hello, world!")
        result = "Hello, world!"
        self.assertEqual(node.to_html(), result)

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        result = "<div><span>child</span></div>"
        self.assertEqual(parent_node.to_html(), result)

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        result = "<div><span><b>grandchild</b></span></div>"
        self.assertEqual(parent_node.to_html(), result)

    def test_to_html_with_many_children(self):
        grandchild_node1 = LeafNode("b", "grandchild1")
        grandchild_node2 = LeafNode("p", "grandchild2")
        grandchild_node3 = LeafNode("a",
                        "grandchild3",
                        props = {
                            "href": "child.com",
                            "target": "_blank",
                        })
        child_node1 = ParentNode("span", [grandchild_node1])
        child_node2 = ParentNode("span", [grandchild_node2, grandchild_node3])
        parent_node = ParentNode("div", [child_node1, child_node2])
        result = '<div><span><b>grandchild1</b></span><span><p>grandchild2</p><a href="child.com" target="_blank">grandchild3</a></span></div>'
        self.assertEqual(parent_node.to_html(), result)

class TestTextToLeaf(unittest.TestCase):
    def test_plain(self):
        node = TextNode("This is a text node", TextType.PLAIN)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold(self):
        node = TextNode("This is a bold node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold node")

    def test_italic(self):
        node = TextNode("This is an italic node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is an italic node")

    def test_code(self):
        node = TextNode("This is a code node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code node")

    def test_link(self):
        node = TextNode("This is a link node", TextType.LINK, url="link.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link node")
        self.assertEqual(html_node.props, {"href" : "link.com"})

    def test_link(self):
        node = TextNode("This is an image node", TextType.IMAGE, url="image.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src" : "image.com", "alt" : "This is an image node"})


if __name__ == "__main__":
    unittest.main()