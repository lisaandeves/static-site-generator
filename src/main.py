from textnode import TextNode

def main():
    text_node = TextNode("text", "type", "link")
    other_node1 = TextNode("text", "type", "link")
    other_node2 = TextNode("text2", "type", "link")
    print(text_node)
    print(text_node == other_node1)
    print(text_node == other_node2)

main()