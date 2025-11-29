from enum import Enum

class BlockType(Enum):
    PARAGRAPH = 1
    HEADING = 2
    CODE = 3
    QUOTE = 4
    UNORDERED_LIST = 5
    ORDERED_LIST = 6

def markdown_to_blocks(text):
    return list(filter(None, map(str.strip, text.split("\n\n"))))

def block_to_block_type(block):
    lines = block.split("\n")
    if block.startswith("#") and block.strip("#").startswith(" "):
        return BlockType.HEADING
    if block.startswith("```") and block.endswith("```"):
        return BlockType.CODE
    if set(map(lambda line: line[0], lines)) == {">"}:
        return BlockType.QUOTE
    if set(map(lambda line: line[0:2], lines)) == {"- "}:
        return BlockType.UNORDERED_LIST
    if list(map(lambda line: line[0:3], lines)) == [f"{n}. " for n in range(1, len(lines)+1)]:
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH