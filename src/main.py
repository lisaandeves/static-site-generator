from blocknode import BlockNode

def main():
    block = BlockNode("""\
```a code block
here
```\
""")
    print(repr(block.text))
    

main()