import os
import shutil
from convert_nodes import markdown_to_html_node

def generate_page(source_path, template_path, target_path):
    print(f"Generating a page from {source_path} to {target_path} using {template_path}.")
    with open(source_path) as f:
        md = f.read()
    with open(template_path) as f:
        template = f.read()
    title = extract_title(md)
    html = markdown_to_html_node(md).to_html()
    document = template.replace(r"{{ Title }}", title).replace(r"{{ Content }}", html)
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    with open(target_path, "w") as f:
        f.write(document)

def extract_title(md):
    lines = [line.strip() for line in md.split("\n\n")]
    h1_lines = [line for line in lines if line.startswith("# ")]
    if len(h1_lines) == 0:
        raise ValueError("No title found")
    return h1_lines[0].strip("# ")

def copy_directory(source, target):
    shutil.rmtree(os.path.abspath(target))
    os.mkdir(os.path.abspath(target))
    copy_directory_recurse(source, target)

def copy_directory_recurse(source, target):
    contents = os.listdir(source)
    for item in contents:
        rel_source = f"{source}/{item}"
        rel_target = f"{target}/{item}"
        abs_source = os.path.abspath(rel_source)
        abs_target = os.path.abspath(rel_target)
        if os.path.isfile(abs_source):
            shutil.copy(abs_source, abs_target)
        elif os.path.isdir(abs_source):
            os.mkdir(os.path.abspath(rel_target))
            copy_directory(rel_source, rel_target)