from generate_pages import copy_directory, generate_pages

def main():
    SOURCE_DIR = "content"
    TEMPLATE_PATH = "template.html"
    TARGET_DIR = "public"

    copy_directory("static", "public")
    generate_pages(SOURCE_DIR, TEMPLATE_PATH, TARGET_DIR)

main()