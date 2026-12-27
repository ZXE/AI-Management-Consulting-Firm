import re
from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate

def write_pdf(markdown_text, path):
    s = getSampleStyleSheet()
    story = []
    for line in markdown_text.splitlines():
        line = line.strip()
        if not line or set(line) <= set("|-: "):
            continue
        level = len(line) - len(line.lstrip("#"))
        style = s[f"Heading{min(level, 3)}"] if level else s["BodyText"]
        text = escape(line.lstrip("# ").replace("\u20b9", "INR "))
        text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
        story.append(Paragraph(text, style))
    SimpleDocTemplate(str(path)).build(story or [Paragraph("Empty report", s["BodyText"])])

def save_reports(client, outputs, root):
    folder = Path(root) / "output" / datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    folder.mkdir(parents=True)
    for i, (name, text) in enumerate(outputs.items(), 1):
        (folder / f"{i}_{name}.md").write_text(text, encoding="utf-8")
    body = "\n\n".join(f"# {n.replace('_', ' ').title()}\n\n{t}" for n, t in outputs.items())
    full = f"# Consulting report: {client}\n\n{body}"
    (folder / "report.md").write_text(full, encoding="utf-8")
    write_pdf(full, folder / "report.pdf")
    return folder
