from enum import Enum
from htmlnode import LeafNode
import markdown

class TextType(Enum):
    PLAIN = 1
    BOLD = 2
    ITALIC = 3
    CODE = 4
    IMAGE = 5
    LINK = 6

class TextNode():
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        return (self.text_type == other.text_type
                and self.text == other.text
                and self.url == other.url)
    
    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type}, {self.url})"
    
def text_to_text_nodes(text):
    nodes = [TextNode(text, TextType.PLAIN)]
    for text_type in TextType:
        nodes = split_text_nodes(nodes, text_type)
    return nodes

def text_node_to_html_node(text_node):
    match text_node.text_type:
        case TextType.PLAIN:
            return LeafNode(None, text_node.text)
        case TextType.BOLD:
            return LeafNode("b", text_node.text)
        case TextType.ITALIC:
            return LeafNode("i", text_node.text)
        case TextType.CODE:
            return LeafNode("code", text_node.text)
        case TextType.LINK:
            return LeafNode("a", text_node.text, props={"href":text_node.url})
        case TextType.IMAGE:
            return LeafNode("img", "", props={"src" : text_node.url, "alt" : text_node.text})
    raise ValueError(f"invalid text type: {text_node.text_type}")

def split_text_nodes(old_nodes, text_type):
    delimiter = text_type_to_delimiter(text_type)
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue
        match text_type:
            case TextType.PLAIN:
                new_nodes.append(node)
            case TextType.IMAGE:
                new_nodes.extend(split_text_nodes_image(node))
            case TextType.LINK:
                new_nodes.extend(split_text_nodes_link(node))
            case _:
                new_nodes.extend(split_text_nodes_other(node, delimiter, text_type))
    return list(filter(lambda node: node.text, new_nodes)) #filters out nodes with empty strings

def split_text_nodes_image(node):
    new_nodes = []
    node_text = node.text
    alttext_url_pairs = markdown.parse_markdown_images(node.text)
    if not alttext_url_pairs:
        return [TextNode(node_text, TextType.PLAIN)]
    while alttext_url_pairs:
        pair = alttext_url_pairs.pop(0)
        node_text = node_text.split(f"![{pair[0]}]({pair[1]})", maxsplit=1)
        new_nodes.append(TextNode(node_text[0], TextType.PLAIN))
        new_nodes.append(TextNode(pair[0], TextType.IMAGE, pair[1]))
        node_text = node_text[1]
    new_nodes.append(TextNode(node_text, TextType.PLAIN))
    return new_nodes

def split_text_nodes_link(node):
    new_nodes = []
    node_text = node.text
    anchor_url_pairs = markdown.parse_markdown_links(node.text)
    if not anchor_url_pairs:
        return [TextNode(node_text, TextType.PLAIN)]
    while anchor_url_pairs:
        pair = anchor_url_pairs.pop(0)
        node_text = node_text.split(f"[{pair[0]}]({pair[1]})", maxsplit=1)
        new_nodes.append(TextNode(node_text[0], TextType.PLAIN))
        new_nodes.append(TextNode(pair[0], TextType.LINK, pair[1]))
        node_text = node_text[1]
    new_nodes.append(TextNode(node_text, TextType.PLAIN))
    return new_nodes

def split_text_nodes_other(node, delimiter, text_type):
    if node.text.count(delimiter) % 2 != 0:
        raise ValueError(f"Opening tag {delimiter} has no corresponding closing tag")
    text_split = node.text.split(delimiter)
    text_type_split = map(lambda i: TextType.PLAIN if i%2==0 else text_type, range(len(text_split)))
    return [TextNode(text, t_type, node.url) for (text, t_type) in zip(text_split, text_type_split)]

def text_type_to_delimiter(text_type):
    match text_type:
        case TextType.BOLD:
            return "**"
        case TextType.ITALIC:
            return "_"
        case TextType.CODE:
            return "`"
        case _:
            return None