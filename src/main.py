from textnode import TextNode, TextType, text_node_to_html_node
from htmlnode import HTMLNode, LeafNode, ParentNode

def main():
    node = TextNode("This is an image node", TextType.IMAGE, url="image.com")
    html_node = text_node_to_html_node(node)
    print(html_node.to_html())

main()