from generate_page import copy_directory, generate_page

def main():
    SOURCE_PATH = "content/index.md"
    TEMPLATE_PATH = "template.html"
    TARGET_PATH = "public/index.html"

    copy_directory("static", "public")
    generate_page(SOURCE_PATH, TEMPLATE_PATH, TARGET_PATH)

main()