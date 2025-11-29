from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
    PLAIN = 1
    BOLD = 2
    ITALIC = 3
    CODE = 4
    LINK = 5
    IMAGE = 6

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

def split_text_nodes(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text.count(delimiter) % 2 != 0:
            raise ValueError(f"Opening tag {delimiter} has no corresponding closing tag")
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue
        text_split = node.text.split(delimiter)
        text_type_split = map(lambda i: TextType.PLAIN if i%2==0 else text_type, range(len(text_split)))
        new_nodes.extend([TextNode(text, t_type, node.url) for (text, t_type) in zip(text_split, text_type_split)])
    return list(filter(lambda node: node.text, new_nodes)) #filters out nodes with empty strings