from block import block_to_block_type

def main():
    block = """
### header3
        """
    block_type = block_to_block_type(block.strip())
    print(block_type)
    

main()