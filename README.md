# Markdown Portfolio Generator

A minimal **Python static site generator** that converts a folder of Markdown files into a clean, responsive HTML portfolio website.

This project is designed to showcase technical writing, project documentation, or personal notes as a static portfolio — without using heavy frameworks.

---

## ✨ Features

- Converts `.md` files to static HTML pages
- Supports YAML-style frontmatter:
  - `title`
  - `date`
  - `tags`
  - `description`
- Auto-generates:
  - Individual project pages
  - Portfolio index page
- Clean, responsive CSS (no frameworks)
- CLI-based usage
- Modular, extensible codebase
- Works on Windows, Linux, macOS

---

## 📁 Project Structure

markdown-portfolio/
│
├── main.py # CLI entry point
├── content/ # Markdown source files
│ └── sample.md
│
├── src/
│ ├── generator.py # Core generation logic
│ ├── templates.py # HTML templates
│ ├── styles.py # CSS generator
│ ├── utils.py # Helper functions
│ └── init.py
│
├── output/ # Generated website (ignored in git)
├── requirements.txt
├── README.md
└── .gitignore

---

## 📝 Markdown Format

Each Markdown file can optionally include frontmatter:

```md
---
title: My First Project
date: 2026-01-15
tags: python, static-site, portfolio
description: A simple static site generator built in Python
---

# My First Project

This content will be converted to HTML.


🚀 Getting Started
'''bash
git clone
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py content output
start output\index.html


⚙️ Requirements

Python 3.9+

markdown library