from generate_pages import copy_directory, generate_pages
import sys

def main():
    STATIC_DIR = "static"
    SOURCE_DIR = "content"
    TEMPLATE_PATH = "template.html"
    TARGET_DIR = "docs"
    base_path = sys.argv[1] if len(sys.argv) > 1 else "/"

    copy_directory(STATIC_DIR, TARGET_DIR)
    generate_pages(SOURCE_DIR, TEMPLATE_PATH, TARGET_DIR, base_path)

main()