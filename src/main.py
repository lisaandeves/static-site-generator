from convert_nodes import text_to_text_nodes

def main():
    text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
    new_nodes = text_to_text_nodes(text)
    print(new_nodes)
    

main()