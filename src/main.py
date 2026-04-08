import os
import sys
from pathlib import Path
from generate_public_content import *

def main():
    dir_path_content = os.path.dirname(os.path.realpath(__file__))

    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    root_path = Path(dir_path_content).parent
    static_path = root_path / "static"
    public_path = root_path / "docs"
    content_path = root_path / "content"  # The whole folder
    template_path = root_path / "template.html"

    print(f"Checking for static files at: {static_path}")
    
    try:
        copy_content(static_path, public_path)
        print("Contents successfully copied!")
    except Exception as e:
        print(f"Error: Contents copy failed: {e}")

    try:
        print("--- Starting Recursive Generation ---")
        generate_pages_recursive(content_path, template_path, public_path, basepath)
        print("--- Site Generation Complete! ---")
    except Exception as e:
        print(f"Error during generation: {e}")


if __name__ == "__main__":
    main()
