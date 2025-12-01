from enum import Enum

class BlockType(Enum):
    PARAGRAPH = 1
    HEADING = 2
    CODE = 3
    QUOTE = 4
    UNORDERED_LIST = 5
    ORDERED_LIST = 6

class BlockNode():
    def __init__(self, text):
        self.text = text
        self.block_type = self.__block_to_block_type()

    def __block_to_block_type(self):
        lines = self.text.split("\n")
        if self.text.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
            return BlockType.HEADING
        if self.text.startswith("```") and self.text.endswith("```"):
            return BlockType.CODE
        if set([line[0] for line in lines]) == {">"}:
            return BlockType.QUOTE
        if set([line[0:2] for line in lines]) == {"- "}:
            return BlockType.UNORDERED_LIST
        if list([line[0:3] for line in lines]) == [f"{n}. " for n in range(1, len(lines)+1)]:
            return BlockType.ORDERED_LIST
        return BlockType.PARAGRAPH
    
    def __repr__(self):
        return f"BlockNode(Text : {self.text[0:20].replace("\n", "")}{"..." if len(self.text) > 20 else ""}, Block type: {self.block_type})"