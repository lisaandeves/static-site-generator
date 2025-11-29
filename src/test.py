import unittest

from textnode import TextNode, TextType
from htmlnode import HTMLNode, LeafNode, ParentNode
from convert_nodes import text_node_to_html_node, split_text_nodes, text_to_text_nodes, parse_markdown_images, parse_markdown_links
from block import BlockType, markdown_to_blocks, block_to_block_type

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

class TestSplitTextNodes(unittest.TestCase):
    def test_code_split(self):
        node = TextNode("This is text with a `code block` word", TextType.PLAIN)
        new_nodes = split_text_nodes([node], TextType.CODE)
        expected_nodes = [
                            TextNode("This is text with a ", TextType.PLAIN),
                            TextNode("code block", TextType.CODE),
                            TextNode(" word", TextType.PLAIN),
                        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_bold_split(self):
        node = TextNode("This is text with **multiple** words **highlighted in** bold", TextType.PLAIN)
        new_nodes = split_text_nodes([node], TextType.BOLD)
        expected_nodes = [
                            TextNode("This is text with ", TextType.PLAIN),
                            TextNode("multiple", TextType.BOLD),
                            TextNode(" words ", TextType.PLAIN),
                            TextNode("highlighted in", TextType.BOLD),
                            TextNode(" bold", TextType.PLAIN),
                        ]

    def test_italic_split(self):
        node = TextNode("This is text with _multiple_ words _italicised_", TextType.PLAIN)
        new_nodes = split_text_nodes([node], TextType.ITALIC)
        expected_nodes = [
                            TextNode("This is text with ", TextType.PLAIN),
                            TextNode("multiple", TextType.ITALIC),
                            TextNode(" words ", TextType.PLAIN),
                            TextNode("italicised", TextType.ITALIC),
                        ]
        
    def test_uneven_tags(self):
        node = TextNode("This is **text** with an odd **number of tags", TextType.PLAIN)
        self.assertRaises(ValueError, split_text_nodes, [node], TextType.BOLD)

    def test_multiple_nodes(self):
        node1 = TextNode("This is text with a `code block` word", TextType.PLAIN)
        node2 = TextNode("This is bold text", TextType.BOLD)
        node3 = TextNode("This is text with a `code block` word", TextType.PLAIN)
        new_nodes = split_text_nodes([node1, node2, node3], TextType.CODE)
        expected_nodes = [
                            TextNode("This is text with a ", TextType.PLAIN),
                            TextNode("code block", TextType.CODE),
                            TextNode(" word", TextType.PLAIN),
                            TextNode("This is bold text", TextType.BOLD),
                            TextNode("This is text with a ", TextType.PLAIN),
                            TextNode("code block", TextType.CODE),
                            TextNode(" word", TextType.PLAIN),
                        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_adjacent_tags(self):
        node = TextNode("This is text with **adjacent****bolds**", TextType.PLAIN)
        new_nodes = split_text_nodes([node], TextType.BOLD)
        expected_nodes = [
                            TextNode("This is text with ", TextType.PLAIN),
                            TextNode("adjacent", TextType.BOLD),
                            TextNode("bolds", TextType.BOLD),
                        ]
        self.assertEqual(new_nodes, expected_nodes)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.PLAIN,
        )
        new_nodes = split_text_nodes([node], TextType.IMAGE)
        expected_nodes = [
                TextNode("This is text with an ", TextType.PLAIN),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.PLAIN),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ]
        self.assertListEqual(new_nodes, expected_nodes)

    def test_split_adjacent_links(self):
        node = TextNode(
            "This is text with [adjacent](https://i.imgur.com/zjjcJKZ.png)[links](https://i.imgur.com/3elNhQu.png)",
            TextType.PLAIN,
        )
        new_nodes = split_text_nodes([node], TextType.LINK)
        expected_nodes = [
                TextNode("This is text with ", TextType.PLAIN),
                TextNode("adjacent", TextType.LINK, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode("links", TextType.LINK, "https://i.imgur.com/3elNhQu.png"),
            ]
        self.assertListEqual(new_nodes, expected_nodes)

    def test_full_split(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        new_nodes = text_to_text_nodes(text)
        expected_nodes = [
                        TextNode("This is ", TextType.PLAIN),
                        TextNode("text", TextType.BOLD),
                        TextNode(" with an ", TextType.PLAIN),
                        TextNode("italic", TextType.ITALIC),
                        TextNode(" word and a ", TextType.PLAIN),
                        TextNode("code block", TextType.CODE),
                        TextNode(" and an ", TextType.PLAIN),
                        TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                        TextNode(" and a ", TextType.PLAIN),
                        TextNode("link", TextType.LINK, "https://boot.dev"),
                    ]
        self.assertListEqual(new_nodes, expected_nodes)
    
    def test_small_split(self):
        text = "This is text with a `code block`"
        new_nodes = text_to_text_nodes(text)
        expected_nodes = [
                            TextNode("This is text with a ", TextType.PLAIN),
                            TextNode("code block", TextType.CODE),
                        ]
        self.assertEqual(new_nodes, expected_nodes)

class TestMarkdownParsing(unittest.TestCase):
    def test_image_parsing(self):
        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        expected = [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")]
        self.assertEqual(parse_markdown_images(text), expected)

    def test_link_parsing(self):
        text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        expected = [("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")]
        self.assertEqual(parse_markdown_links(text), expected)

class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        text = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
        """
        blocks = markdown_to_blocks(text)
        expected = [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
        ]
        self.assertEqual(blocks,expected)

    def test_markdown_to_blocks_whitespace(self):
        text = """
paragraph1



     paragraph2  

        """
        expected = [
                "paragraph1",
                "paragraph2",
        ]

class TestBlockToBlockType(unittest.TestCase):
    def test_heading_block(self):
        block = """
### header3
        """
        block_type = block_to_block_type(block.strip())
        self.assertEqual(block_type, BlockType.HEADING)
        
    def test_code_block(self):
        block = """
```a code block
here
```
        """
        block_type = block_to_block_type(block.strip())
        self.assertEqual(block_type, BlockType.CODE)
        
    def test_quote_block(self):
        block = """
>yes
>no
>can you repeat
        """
        block_type = block_to_block_type(block.strip())
        self.assertEqual(block_type, BlockType.QUOTE)
        
    def test_ulist_block(self):
        block = """
- yes
- no
- can you repeat
        """
        block_type = block_to_block_type(block.strip())
        self.assertEqual(block_type, BlockType.UNORDERED_LIST)
        
    def test_olist_block(self):
        block = """
1. first
2. second
3. third
        """
        block_type = block_to_block_type(block.strip())
        self.assertEqual(block_type, BlockType.ORDERED_LIST)

if __name__ == "__main__":
    unittest.main()