from pathlib import Path
import shutil
import os
from block_operations import markdown_to_html_node
from htmlnode import *

def copy_content(source: str | Path, destination: str | Path) -> None:
    delete_files_on_dir(destination)
    shutil.copytree(source, destination, dirs_exist_ok=True)
    
    

def delete_files_on_dir(public_path: str| Path):
    output_dir = Path(public_path)

    if not output_dir.exists():
        output_dir.mkdir(parents=True)
        return

    for item in output_dir.iterdir():
        try:
            if item.is_file() or item.is_symlink():
                item.unlink()
            elif item.is_dir():
                shutil.rmtree(item)
        except Exception as e:
            print(f"Error: Could not delete {item}: {e} ")


def extract_title(markdown: str) -> str:
    """
        Pull the h1 header from the markdown file.
        If there is no h1 header, raise an exception.
    """
    lines = markdown.splitlines()
    for line in lines:
        clean_line = line.strip()
        if clean_line.startswith("# "):
            return clean_line[2:].strip()
    raise ValueError("No h1 header found in the markdown file")

def read_file(file_path: str | Path)-> str:
    path = Path(file_path)
    # read_text() opens, reads, and closes the file for you
    return path.read_text(encoding="utf-8")
    
def generate_page(from_path: str | Path , template_path: str | Path, dest_path: str | Path, basepath: str | Path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    markdown = read_file(from_path)
    template = read_file(template_path)
    html_node = markdown_to_html_node(markdown)

    content_html = html_node.to_html()
    page_title = extract_title(markdown)

    full_html = template.replace("{{ Title }}", page_title)
    full_html = full_html.replace("{{ Content }}", content_html)

    safe_base = basepath if basepath.endswith("/") else f"{basepath}/"

    full_html = full_html.replace('href="/', f'href="{safe_base}')
    full_html = full_html.replace('src="/', f'src="{safe_base}')

    dest_dir = os.path.dirname(dest_path)
    if dest_dir != "":
        os.makedirs(dest_dir, exist_ok=True)

    with open(dest_path, "w") as f:
        f.write(full_html)

def generate_pages_recursive(dir_path_content: Path, template_path: Path, dest_dir_path: Path, basepath: str | Path):
    # Iterate over every item in the content directory
    for item in dir_path_content.iterdir():
        # If it's a file, check if it's markdown
        if item.is_file():
            if item.suffix == ".md":
                # Determine the destination path (swap .md for .html)
                # example: content/books/index.md -> public/books/index.html
                relative_path = item.relative_to(dir_path_content)
                dest_path = dest_dir_path / relative_path.with_suffix(".html")
                
                
                generate_page(item, template_path, dest_path, basepath)
        
        # If it's a directory, recurse into it!
        elif item.is_dir():
            new_dest_dir = dest_dir_path / item.name
            generate_pages_recursive(item, template_path, new_dest_dir, basepath)






    