"""Build a restrained graduate-monograph PDF from the working manuscript."""

import re
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
)


ROOT = Path(__file__).parents[1]
SOURCE = ROOT / "manuscript" / "working-manuscript.md"
TARGET = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "output" / "pdf" / "canonical-interaction-decomposition-current.pdf"


def clean_inline(text):
    replacements = {
        r"\subseteq": " subseteq ",
        r"\sum": "sum",
        r"\mu": "mu",
        r"\eta": "eta",
        r"\Delta": "Delta",
        r"\varepsilon": "epsilon",
        r"\rho": "rho",
        r"\sigma": "sigma",
        r"\Omega": "Omega",
        r"\mathbb": "",
        r"\mathbf": "",
        r"\mathcal": "",
        r"\operatorname": "",
        r"\binom": "binom",
        r"\wedge": " meet ",
        r"\to": " -> ",
        r"\circ": " after ",
        r"\ldots": "...",
        r"\cdots": "...",
        r"\times": " x ",
        r"\otimes": " tensor ",
        r"\qquad": "    ",
        r"\le": " <= ",
        r"\ne": " != ",
        r"\in": " in ",
        r"\varnothing": "empty",
        r"\quad": "   ",
        r"\qquad": "   ",
        r"\begin{cases}": "",
        r"\end{cases}": "",
    }
    for source, target in replacements.items():
        text = text.replace(source, target)
    text = re.sub(r"\\text\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\(big|Big|left|right)", "", text)
    text = text.replace("{", "").replace("}", "")
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"`([^`]+)`", r"<font name='Courier'>\1</font>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", text)
    text = text.replace("\\(", "").replace("\\)", "")
    text = text.replace("\\[", "").replace("\\]", "")
    return text


class MonographDoc(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(
            filename,
            pagesize=LETTER,
            leftMargin=0.95 * inch,
            rightMargin=0.85 * inch,
            topMargin=0.8 * inch,
            bottomMargin=0.8 * inch,
            title="Canonical Interaction Decomposition",
            author="Karl Schultze",
        )
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="body")
        self.addPageTemplates(
            [
                PageTemplate(id="title", frames=frame),
                PageTemplate(id="body", frames=frame, onPage=self.decorate),
            ]
        )

    @staticmethod
    def decorate(canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#9A9082"))
        canvas.setLineWidth(0.35)
        canvas.line(doc.leftMargin, 0.57 * inch, LETTER[0] - doc.rightMargin, 0.57 * inch)
        canvas.setFillColor(colors.HexColor("#5E584F"))
        canvas.setFont("Times-Roman", 8)
        canvas.drawString(doc.leftMargin, 0.37 * inch, "Canonical Interaction Decomposition")
        canvas.drawRightString(LETTER[0] - doc.rightMargin, 0.37 * inch, str(doc.page))
        canvas.restoreState()


styles = getSampleStyleSheet()
body = ParagraphStyle(
    "MonographBody",
    parent=styles["BodyText"],
    fontName="Times-Roman",
    fontSize=9.9,
    leading=13.6,
    alignment=TA_JUSTIFY,
    textColor=colors.HexColor("#211F1B"),
    spaceAfter=7,
)
h1 = ParagraphStyle(
    "H1",
    parent=styles["Heading1"],
    fontName="Times-Bold",
    fontSize=18,
    leading=22,
    textColor=colors.HexColor("#23364A"),
    spaceBefore=15,
    spaceAfter=10,
    keepWithNext=True,
)
h2 = ParagraphStyle(
    "H2",
    parent=styles["Heading2"],
    fontName="Times-Bold",
    fontSize=13,
    leading=16,
    textColor=colors.HexColor("#3B5064"),
    spaceBefore=11,
    spaceAfter=6,
    keepWithNext=True,
)
equation = ParagraphStyle(
    "Equation",
    parent=body,
    fontName="Times-Italic",
    fontSize=10,
    leading=14,
    alignment=TA_CENTER,
    leftIndent=20,
    rightIndent=20,
    spaceBefore=5,
    spaceAfter=8,
)
bullet = ParagraphStyle(
    "Bullet",
    parent=body,
    alignment=TA_LEFT,
    leftIndent=18,
    firstLineIndent=-10,
)


def story_from_markdown(text):
    lines = text.splitlines()
    story = []
    paragraph = []
    in_math = False
    math_lines = []
    heading_count = 0

    def flush():
        if paragraph:
            story.append(Paragraph(clean_inline(" ".join(paragraph)), body))
            paragraph.clear()

    for line in lines:
        stripped = line.strip()
        if stripped == "$$" or stripped == "\\[" or stripped == "\\]":
            flush()
            if in_math:
                story.append(Paragraph(clean_inline(" ".join(math_lines)), equation))
                math_lines.clear()
            in_math = not in_math
            continue
        if in_math:
            math_lines.append(stripped)
            continue
        if stripped.startswith("\\["):
            flush()
            math_lines = [stripped[2:]]
            in_math = True
            continue
        if stripped.endswith("\\]") and in_math:
            math_lines.append(stripped[:-2])
            story.append(Paragraph(clean_inline(" ".join(math_lines)), equation))
            math_lines.clear()
            in_math = False
            continue
        if not stripped:
            flush()
            continue
        if stripped == "---":
            flush()
            story.append(Spacer(1, 7))
            continue
        if stripped.startswith("# "):
            flush()
            if heading_count:
                story.append(PageBreak())
            story.append(Paragraph(clean_inline(stripped[2:]), h1))
            heading_count += 1
            continue
        if stripped.startswith("## "):
            flush()
            story.append(Paragraph(clean_inline(stripped[3:]), h1))
            continue
        if stripped.startswith("### "):
            flush()
            story.append(Paragraph(clean_inline(stripped[4:]), h2))
            continue
        if stripped.startswith("- "):
            flush()
            story.append(Paragraph("&#8226;&nbsp; " + clean_inline(stripped[2:]), bullet))
            continue
        if re.match(r"^\d+\.\s", stripped):
            flush()
            story.append(Paragraph(clean_inline(stripped), bullet))
            continue
        paragraph.append(stripped)
    flush()
    return story


def build():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    text = SOURCE.read_text(encoding="utf-8")
    preface = text.find("## Preface")
    if preface >= 0:
        text = text[preface:]
    story = [
        Spacer(1, 1.15 * inch),
        Paragraph(
            "CANONICAL INTERACTION<br/>DECOMPOSITION",
            ParagraphStyle(
                "Title",
                fontName="Times-Bold",
                fontSize=27,
                leading=32,
                alignment=TA_CENTER,
                textColor=colors.HexColor("#23364A"),
            ),
        ),
        Spacer(1, 0.35 * inch),
        Paragraph(
            "A finite theory of coalition inversion,<br/>orthogonal splitting, and stability",
            ParagraphStyle(
                "Subtitle",
                fontName="Times-Italic",
                fontSize=13,
                leading=18,
                alignment=TA_CENTER,
                textColor=colors.HexColor("#5E584F"),
            ),
        ),
        Spacer(1, 1.1 * inch),
        Paragraph(
            "Karl Schultze",
            ParagraphStyle("Author", fontName="Times-Roman", fontSize=14, alignment=TA_CENTER),
        ),
        Spacer(1, 0.2 * inch),
        Paragraph(
            "Research draft - Sprint-001202",
            ParagraphStyle("Edition", fontName="Times-Roman", fontSize=10, alignment=TA_CENTER),
        ),
        NextPageTemplate("body"),
        PageBreak(),
    ]
    story.extend(story_from_markdown(text))
    MonographDoc(str(TARGET)).build(story)
    print(TARGET)


if __name__ == "__main__":
    build()
