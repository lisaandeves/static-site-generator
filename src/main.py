from textnode import TextNode, TextType, split_text_nodes
from htmlnode import HTMLNode, LeafNode, ParentNode

def main():
    node1 = TextNode("This is text with a `code block` word", TextType.PLAIN)
    node2 = TextNode("This is bold text", TextType.BOLD)
    node3 = TextNode("This is text with a `code block` word", TextType.PLAIN)
    new_nodes = split_text_nodes([node1, node2, node3], "`", TextType.CODE)
    print(new_nodes)

main()