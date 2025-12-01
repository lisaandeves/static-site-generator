from enum import Enum

class BlockType(Enum):
    HEADING_1 = 1
    HEADING_2 = 2
    HEADING_3 = 3
    HEADING_4 = 4
    HEADING_5 = 5
    HEADING_6 = 6
    PARAGRAPH = 7
    CODE = 8
    QUOTE = 9
    UNORDERED_LIST = 10
    ORDERED_LIST = 11

class BlockNode():
    def __init__(self, text):
        self.text = text
        self.block_type = self.__block_to_block_type()

    def __block_to_block_type(self):
        if self.text.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
            header_size = len(self.text.split()[0])
            self.text = self.text.lstrip("#").strip().replace("\n", " ")
            return BlockType(header_size)
        if self.text.startswith("```") and self.text.endswith("```"):
            self.text = self.text[4:-3]
            return BlockType.CODE
                
        lines = self.text.split("\n")
        if set([line[0] for line in lines]) == {">"}:
            self.text = " ".join([line[2:] for line in lines])
            return BlockType.QUOTE
        if set([line[0:2] for line in lines]) == {"- "}:
            self.text = "\n".join([line[2:] for line in lines])
            return BlockType.UNORDERED_LIST
        if list([line[0:3] for line in lines]) == [f"{n}. " for n in range(1, len(lines)+1)]:
            self.text = "\n".join([line[3:] for line in lines])
            return BlockType.ORDERED_LIST
        self.text = self.text.replace("\n", " ")
        return BlockType.PARAGRAPH
    
    def __repr__(self):
        return f"BlockNode(Text : {self.text[0:20].replace("\n", "")}{"..." if len(self.text) > 20 else ""}, Block type: {self.block_type})"