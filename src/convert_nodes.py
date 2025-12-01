from textnode import TextNode, TextType
from htmlnode import LeafNode
from blocknode import BlockNode
import re

def text_to_html_node(text):
    pass

def text_to_text_nodes(text):
    nodes = [TextNode(text, TextType.PLAIN)]
    for text_type in TextType:
        nodes = split_text_nodes(nodes, text_type)
    return nodes

def text_to_block_nodes(text):
    return [BlockNode(block.strip()) for block in text.split("\n\n") if block.strip()]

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
    delimiter = text_type.text_type_to_delimiter()
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue
        match text_type:
            case TextType.PLAIN:
                new_nodes.append(node)
            case TextType.IMAGE | TextType.LINK:
                new_nodes.extend(split_text_nodes_url(node, text_type))
            case _:
                new_nodes.extend(split_text_nodes_delimited(node, delimiter, text_type))
    return [node for node in new_nodes if node.text] #filters out nodes with empty strings

def split_text_nodes_url(node, text_type):
    new_nodes = []
    node_text = node.text
    if text_type == TextType.LINK:
        text_url_pairs = parse_markdown_links(node.text)
        exclam = ""
    if text_type == TextType.IMAGE:
        text_url_pairs = parse_markdown_images(node.text)
        exclam = "!"
    if not text_url_pairs:
        return [TextNode(node_text, TextType.PLAIN)]
    while text_url_pairs:
        pair = text_url_pairs.pop(0)
        node_text = node_text.split(f"{exclam}[{pair[0]}]({pair[1]})", maxsplit=1)
        new_nodes.append(TextNode(node_text[0], TextType.PLAIN))
        new_nodes.append(TextNode(pair[0], text_type, pair[1]))
        node_text = node_text[1]
    new_nodes.append(TextNode(node_text, TextType.PLAIN))
    return new_nodes

def split_text_nodes_delimited(node, delimiter, text_type):
    if node.text.count(delimiter) % 2 != 0:
        raise ValueError(f"Opening tag {delimiter} has no corresponding closing tag")
    text_split = node.text.split(delimiter)
    text_type_split = [TextType.PLAIN if i%2==0 else text_type for i in range(len(text_split))]
    return [TextNode(text, t_type, node.url) for (text, t_type) in zip(text_split, text_type_split)]

def parse_markdown_images(text):
    return re.findall(r"!\[(.+?)\]\((.+?)\)", text)

def parse_markdown_links(text):
    return re.findall(r"\[(.+?)\]\((.+?)\)", text)