def markdown_to_blocks(text):
    return list(filter(None, map(str.strip, text.split("\n\n"))))