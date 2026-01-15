from pathlib import Path
import re
import html
import markdown

from .utils import slugify, parse_date
from .templates import index_template, project_template
from .styles import generate_css


class PortfolioGenerator:
    def __init__(self, input_dir: str, output_dir: str):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

    def extract_metadata(self, content: str):
        metadata = {
            "title": "Untitled",
            "date": "",
            "tags": [],
            "description": ""
        }

        if content.startswith("---"):
            parts = content.split("---", 2)
            frontmatter = parts[1]
            content = parts[2]

            for line in frontmatter.splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    if key.strip() == "tags":
                        metadata["tags"] = [t.strip() for t in value.split(",")]
                    else:
                        metadata[key.strip()] = value.strip()

        if metadata["title"] == "Untitled":
            match = re.search(r"^#\s+(.*)", content, re.MULTILINE)
            if match:
                metadata["title"] = match.group(1)

        return metadata, content

    def generate(self):
        projects = []

        for md_file in self.input_dir.glob("*.md"):
            raw = md_file.read_text(encoding="utf-8")
            meta, body = self.extract_metadata(raw)

            html_body = markdown.markdown(
                body,
                extensions=["fenced_code", "tables"]
            )

            filename = slugify(meta["title"]) + ".html"

            page = project_template(
                html.escape(meta["title"]),
                meta["date"],
                "".join(f'<span class="tag">{t}</span>' for t in meta["tags"]),
                html_body
            )

            (self.output_dir / filename).write_text(page, encoding="utf-8")

            projects.append({
                "title": meta["title"],
                "date": meta["date"],
                "date_obj": parse_date(meta["date"]),
                "filename": filename
            })

        projects.sort(key=lambda x: x["date_obj"], reverse=True)

        cards = ""
        for p in projects:
            cards += f"""
            <div class="card">
                <h2><a href="{p['filename']}">{p['title']}</a></h2>
                <p>{p['date']}</p>
            </div>
            """

        (self.output_dir / "index.html").write_text(
            index_template(cards),
            encoding="utf-8"
        )

        (self.output_dir / "styles.css").write_text(
            generate_css(),
            encoding="utf-8"
        )

        print("✅ Portfolio generated successfully!")
        print((self.output_dir / "index.html").resolve())
