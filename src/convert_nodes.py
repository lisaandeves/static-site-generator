from textnode import TextNode, TextType
from htmlnode import LeafNode, ParentNode
from blocknode import BlockNode, BlockType
import re

def markdown_to_html_node(md):
    block_nodes = text_to_block_nodes(md)
    children = [block_node_to_html_node(block_node) for block_node in block_nodes]
    return ParentNode("div", children)

def text_to_block_nodes(text):
    return [BlockNode(block.strip()) for block in text.split("\n\n") if block.strip()]

def block_node_to_html_node(block_node):
    match block_node.block_type:
        case BlockType.HEADING_1:
            return block_node_to_html_node_simple(block_node, "h1")
        case BlockType.HEADING_2:
            return block_node_to_html_node_simple(block_node, "h2")
        case BlockType.HEADING_3:
            return block_node_to_html_node_simple(block_node, "h3")
        case BlockType.HEADING_4:
            return block_node_to_html_node_simple(block_node, "h4")
        case BlockType.HEADING_5:
            return block_node_to_html_node_simple(block_node, "h5")
        case BlockType.HEADING_6:
            return block_node_to_html_node_simple(block_node, "h6")
        case BlockType.PARAGRAPH:
            return block_node_to_html_node_simple(block_node, "p")
        case BlockType.QUOTE:
            return block_node_to_html_node_simple(block_node, "blockquote")
        case BlockType.CODE:
            code_node = LeafNode("code", block_node.text)
            return ParentNode("pre", [code_node])
        case BlockType.UNORDERED_LIST:
            return block_node_to_html_node_list(block_node, "ul")
        case BlockType.ORDERED_LIST:
            return block_node_to_html_node_list(block_node, "ol")

def block_node_to_html_node_simple(block_node, html_tag):
    inline_children = [text_node_to_html_node(text_node) for text_node in text_to_text_nodes(block_node.text)]
    if inline_children:
        return ParentNode(html_tag, inline_children)
    return LeafNode(html_tag, block_node.text)

def block_node_to_html_node_list(block_node, html_tag):
    lines = block_node.text.split("\n")
    children = []
    for line in lines:
        grandchildren = [text_node_to_html_node(text_node) for text_node in text_to_text_nodes(line)]
        if grandchildren:
            children.append(ParentNode("li", grandchildren))
        else:
            children.append(LeafNode("li", line))
    return ParentNode(html_tag, children)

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
        text_url_pairs = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", node.text)
        exclam = ""
    if text_type == TextType.IMAGE:
        text_url_pairs = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", node.text)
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