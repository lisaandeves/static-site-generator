import re

def parse_markdown_images(text):
    return re.findall(r"!\[(.+?)\]\((.+?)\)", text)

def parse_markdown_links(text):
    return re.findall(r"\[(.+?)\]\((.+?)\)", text)