from enum import Enum

class TextType(Enum):
    PLAIN = 1
    BOLD = 2
    ITALIC = 3
    CODE = 4
    IMAGE = 5
    LINK = 6

    def text_type_to_delimiter(self):
        match self:
            case TextType.BOLD:
                return "**"
            case TextType.ITALIC:
                return "_"
            case TextType.CODE:
                return "`"
            case _:
                return None

class TextNode():
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        return (self.text_type == other.text_type
                and self.text == other.text
                and self.url == other.url)
    
    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type}, {self.url})"