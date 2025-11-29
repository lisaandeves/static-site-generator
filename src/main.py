from textnode import TextNode, TextType, split_text_nodes

def main():
    node = TextNode(
            "This is text with [adjacent](https://i.imgur.com/zjjcJKZ.png)[links](https://i.imgur.com/3elNhQu.png)",
            TextType.PLAIN,
        )
    new_nodes = split_text_nodes([node], TextType.LINK)
    print(new_nodes)
    

main()