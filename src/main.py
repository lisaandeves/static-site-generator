from textnode import TextNode
from htmlnode import HTMLNode

def main():
    text_node = TextNode("text", "type", "link")
    print(text_node)
    html_child1 = HTMLNode()
    html_child2 = HTMLNode("a")
    html_node = HTMLNode("p", "text", [html_child1, html_child2], {"href": "https://www.google.com","target": "_blank",})
    print(html_child1)
    print(html_child2)
    print(html_node)

main()