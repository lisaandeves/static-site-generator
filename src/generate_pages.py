import os
import shutil
from convert_nodes import markdown_to_html_node

def generate_pages(source_dir, template_path, target_dir, base_path):
    contents = os.listdir(source_dir)
    for path in contents:
        rel_source = f"{source_dir}/{path}"
        rel_target = f"{target_dir}/{path}"
        abs_source = os.path.abspath(rel_source)
        if os.path.isfile(abs_source) and path.endswith(".md"):
            generate_page(rel_source, template_path, f"{rel_target[:-3]}.html", base_path)
        elif os.path.isdir(abs_source):
            generate_pages(rel_source, template_path, rel_target, base_path)

def generate_page(source_path, template_path, target_path, base_path):
    print(f"Generating a page from {source_path} to {target_path} using {template_path}.")
    with open(source_path) as f:
        md = f.read()
    with open(template_path) as f:
        template = f.read()
    title = extract_title(md)
    html = markdown_to_html_node(md).to_html()
    document = template.replace(r"{{ Title }}", title).replace(r"{{ Content }}", html)
    document = document.replace(r'href="/', f'href="{base_path}').replace(r'src="/', f'src="{base_path}')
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
    abs_target = os.path.abspath(target)
    if os.path.exists(abs_target):
        shutil.rmtree(abs_target)
    os.mkdir(os.path.abspath(target))
    copy_directory_recurse(source, target)

def copy_directory_recurse(source_path, target_path):
    contents = os.listdir(source_path)
    for path in contents:
        rel_source = f"{source_path}/{path}"
        rel_target = f"{target_path}/{path}"
        abs_source = os.path.abspath(rel_source)
        abs_target = os.path.abspath(rel_target)
        if os.path.isfile(abs_source):
            shutil.copy(abs_source, abs_target)
        elif os.path.isdir(abs_source):
            os.mkdir(os.path.abspath(rel_target))
            copy_directory(rel_source, rel_target)