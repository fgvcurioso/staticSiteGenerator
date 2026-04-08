# 🚀 Python Static Site Generator (SSG) (from boot.dev project)

A lightweight, local-first static site generator built from scratch in Python. This tool transforms raw Markdown files into a structured HTML website using custom templates and recursive directory mirroring.

## 🛠 Features

* **Recursive Directory Walking**: Automatically mirrors your `content/` folder structure into the `public/` folder.
* **Markdown to HTML**: Custom parser supporting Headings, Bold, Italic, Code blocks, Lists, Links, and Images.
* **Template Injection**: Uses a central `template.html` with `{{ Title }}` and `{{ Content }}` placeholders.
* **Static Asset Management**: Automatically syncs CSS and images from a `static/` directory to production.
* **Robust Node System**: Built on a custom `HTMLNode` tree logic with specific leaf and parent node handling.

## 📁 Project Structure

```text
.
├── content/          # Your raw Markdown files (supports nested folders)
├── static/           # CSS, images, and other assets
├── public/           # Generated HTML site (Created on build)
├── template.html     # The HTML skeleton for your site
├── src/              # Python source code
│   └── main.py       # The entry point for generation
└── tests/            # Unit tests for the engine logic