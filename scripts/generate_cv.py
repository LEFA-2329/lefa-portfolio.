"""Generate the editable Word CV and matching online CV.

Install python-docx. To create the matching PDF, install LibreOffice and use
--pdf (optionally --soffice /path/to/soffice).
"""
from pathlib import Path
from html import escape
import argparse
import subprocess
import tempfile
import shutil

from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT

DIST = Path(__file__).resolve().parents[1] / "dist"
NAME = "Lefa Lazy Malatji"
TITLE = "Software Engineer and NLP Researcher"
LOCATION = "Johannesburg, South Africa"
PHONE = "+27 69 729 4309"
EMAIL = "lmalatjitech@gmail.com"
LINKS = [
    ("lefamalatji.co.za", "https://lefamalatji.co.za/"),
    ("GitHub", "https://github.com/LEFA-2329"),
    ("LinkedIn", "https://www.linkedin.com/in/lefa-malatji-574984276"),
]
SUMMARY = (
    "Software engineer with practical experience developing web applications, REST APIs and relational "
    "databases. Lecturer and Module Lead, MSc Computer Science candidate and published NLP researcher "
    "focused on low-resource language technology."
)
PROJECTS = [
    ("StudyLab", "JavaScript, HTML, CSS, SQL", "https://lefamalatji.co.za/studylab/",
     "Built a live learning platform with pseudocode tracing, flowcharts, SQL practice and automatic answer checking across seven sample datasets."),
    ("HelpDeskHub", "C#, ASP.NET Core, PostgreSQL", None,
     "Developing a help desk API; implemented REST endpoints for departments, users and tickets, with ASP.NET Core Identity and Entity Framework Core."),
    ("Store Hub", "PHP, PostgreSQL", "https://github.com/LEFA-2329/Advanced-E-Commerce-Marketplace-Platform",
     "Developed a multi-role e-commerce platform with intelligent product search, business intelligence reporting and a session-aware support chatbot."),
    ("Diopong Primary School", "HTML, CSS, JavaScript", "https://diopongprimary.co.za/",
     "Built a responsive school website with 160 bilingual Grade R-7 activities, worksheet downloads and Ask Diopong FAQs."),
]
SKILLS = [
    ("Development", "C#, ASP.NET Core, MVC, REST APIs, PHP, JavaScript, HTML, CSS, Python"),
    ("Databases", "PostgreSQL, SQL Server, MySQL, SQL, Entity Framework Core"),
    ("Tools", "Git, GitHub, Docker, Swagger"),
    ("AI and NLP", "TensorFlow, Keras, FNet, LSTM, mBERT, model evaluation"),
]
EXPERIENCE = [
    ("Lecturer and Module Lead", "Rosebank College, current",
     "Teach programming, C#, ASP.NET and databases; lead modules and develop practical learning resources and assessments."),
    ("Software Engineering", "Simplifon, one year",
     "Developed and maintained web applications and managed the PostgreSQL databases supporting them."),
    ("Academic Tutor", "University of Limpopo, three years",
     "Tutored programming, web development and advanced databases."),
]
EDUCATION = [
    ("MSc Computer Science", "University of Limpopo, 2026 to present (in progress)"),
    ("BSc Honours Computer Science", "University of Limpopo, 2025"),
    ("BSc Mathematical Sciences (Computer Science and Statistics)", "University of Limpopo, 2021 to 2024"),
]
PUBLICATION = "Investigating Data Scarcity and Model Adaptation for Sepedi-English Code-Switching Text-Generation."
PUBLICATION_AUTHORS = "Lefa L. Malatji (lead author), Thipe I. Modipa (co-author)"
RESEARCH = "Data scarcity in Sepedi-English text generation using FNet, LSTM and mBERT."
LANGUAGES = "Sepedi and English"
VERSION = "23"

def make_docx():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.top_margin = Mm(14)
    sec.bottom_margin = Mm(14)
    sec.left_margin = sec.right_margin = Mm(17)
    styles = doc.styles
    def configure(name, size, bold=False, before=0, after=0, line=1.07, keep=False, color="202020"):
        style = styles[name] if name in styles else styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style.font.name = "Arial"
        style.font.size = Pt(size)
        style.font.bold = bold
        style.font.italic = False
        style.font.color.rgb = RGBColor.from_string(color)
        rpr = style.element.get_or_add_rPr()
        rf = rpr.rFonts
        if rf is not None:
            for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
                rf.attrib.pop(qn("w:"+attr), None)
        fmt = style.paragraph_format
        fmt.space_before, fmt.space_after = Pt(before), Pt(after)
        fmt.line_spacing = line
        fmt.keep_with_next = keep
        fmt.widow_control = True
        return style
    configure("Normal", 10.5, after=3)
    configure("Title", 25, bold=True, after=2, keep=True)
    configure("Subtitle", 12, bold=True, after=5, keep=True, color="383838")
    configure("Contact", 9.5, after=1.5, keep=True, color="404040")
    configure("Heading 1", 12, bold=True, before=10, after=4, keep=True)
    configure("Entry", 10.5, bold=True, before=4, after=1, keep=True)
    configure("Degree", 10.5, after=3)
    configure("Skill", 10.5, after=2)
    for border in styles["Title"].element.xpath("./w:pPr/w:pBdr/w:bottom"):
        border.set(qn("w:val"), "nil")
    doc.core_properties.title = NAME + " - Curriculum Vitae"
    doc.core_properties.author = NAME
    def add(text, style="Normal"):
        return doc.add_paragraph(text, style)
    def link(p, label, url, bold=False):
        rel = p.part.relate_to(url, RT.HYPERLINK, is_external=True)
        hyp = OxmlElement("w:hyperlink")
        hyp.set(qn("r:id"), rel)
        run = OxmlElement("w:r")
        props = OxmlElement("w:rPr")
        col = OxmlElement("w:color"); col.set(qn("w:val"), "202020"); props.append(col)
        underline = OxmlElement("w:u"); underline.set(qn("w:val"), "single"); props.append(underline)
        if bold:
            b = OxmlElement("w:b"); props.append(b)
        run.append(props)
        t = OxmlElement("w:t"); t.text = label; run.append(t)
        hyp.append(run); p._p.append(hyp)
    def section(text):
        add(text.upper(), "Heading 1")
    def entry(title, meta, description, url=None):
        p = add("", "Entry")
        if url: link(p, title, url, True)
        else: p.add_run(title)
        r = p.add_run("  ("+meta+")")
        r.bold = False; r.font.size = Pt(9.5); r.font.color.rgb = RGBColor.from_string("404040")
        add(description)
    add(NAME, "Title")
    add(TITLE, "Subtitle")
    p = add(LOCATION + ", " + PHONE + ", ", "Contact")
    link(p, EMAIL, "mailto:"+EMAIL)
    p = add("", "Contact")
    for i, (label, url) in enumerate(LINKS):
        if i: p.add_run(", ")
        link(p, label, url)
    section("Professional profile")
    add(SUMMARY)
    section("Selected projects")
    for name, tech, url, description in PROJECTS:
        entry(name, tech, description, url)
    section("Technical skills")
    for label, value in SKILLS:
        p = add("", "Skill")
        p.add_run(label+": ").bold = True
        p.add_run(value)
    section("Professional experience")
    for title, meta, description in EXPERIENCE:
        entry(title, meta, description)
    section("Education")
    for title, meta in EDUCATION:
        p = add("", "Degree")
        p.add_run(title).bold = True
        p.add_run(", "+meta)
    section("Research and publication")
    p = add("")
    p.add_run(PUBLICATION).bold = True
    p.paragraph_format.keep_with_next = True
    add(PUBLICATION_AUTHORS)
    p = add("")
    p.add_run("MSc research: ").bold = True
    p.add_run(RESEARCH)
    p = add("")
    p.add_run("Languages: ").bold=True
    p.add_run(LANGUAGES)
    doc.save(DIST / "Lefa-Malatji-CV.docx")

def make_pdf(soffice):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([soffice, "-env:UserInstallation="+Path(tmp).as_uri(), "--headless",
                        "--convert-to", "pdf", "--outdir", str(DIST),
                        str(DIST / "Lefa-Malatji-CV.docx")], check=True)
    if not (DIST / "Lefa-Malatji-CV.pdf").is_file():
        raise RuntimeError("PDF conversion did not produce a file")

def make_html():
    h = escape
    def entry(name, meta, description, url=None):
        title = f'<a href="{h(url)}">{h(name)}</a>' if url else h(name)
        return f'<article><h3>{title} <span>{h(meta)}</span></h3><p>{h(description)}</p></article>'
    projects = "\n      ".join(entry(name, tech, desc, url) for name, tech, url, desc in PROJECTS)
    experiences = "\n      ".join(entry(title, meta, desc) for title, meta, desc in EXPERIENCE)
    skills = "\n      ".join(f'<div><dt>{h(key)}</dt><dd>{h(value)}</dd></div>' for key, value in SKILLS)
    education = "\n      ".join(f'<p><strong>{h(title)}</strong>, {h(meta)}</p>' for title, meta in EDUCATION)
    links = ", ".join(f'<a href="{h(url)}">{h(label)}</a>' for label, url in LINKS)
    content = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-src 'none'">
  <title>{h(NAME)}, Curriculum Vitae</title>
  <link rel="stylesheet" href="./cv.css?v=6">
</head>
<body>
  <nav class="cv-nav" aria-label="CV navigation">
    <a href="../">Back to portfolio</a>
    <div class="downloads">
      <a class="download primary" href="../Lefa-Malatji-CV.pdf?v={VERSION}" download="Lefa-Malatji-CV.pdf">Download PDF</a>
      <a class="download" href="../Lefa-Malatji-CV.docx?v={VERSION}" download="Lefa-Malatji-CV.docx">Download Word</a>
    </div>
  </nav>
  <main>
    <header>
      <h1>{h(NAME)}</h1>
      <p class="role">{h(TITLE)}</p>
      <p class="contact">{h(LOCATION)}, <a href="tel:+27697294309">{h(PHONE)}</a>, <a href="mailto:{h(EMAIL)}">{h(EMAIL)}</a><br>{links}</p>
    </header>
    <section>
      <h2>Professional profile</h2>
      <p>{h(SUMMARY)}</p>
    </section>
    <section>
      <h2>Selected projects</h2>
      {projects}
    </section>
    <section>
      <h2>Technical skills</h2>
      <dl>
      {skills}
      </dl>
    </section>
    <section>
      <h2>Professional experience</h2>
      {experiences}
    </section>
    <section>
      <h2>Education</h2>
      {education}
    </section>
    <section>
      <h2>Research and publication</h2>
      <p><strong>{h(PUBLICATION)}</strong></p>
      <p>{h(PUBLICATION_AUTHORS)}</p>
      <p><strong>MSc research:</strong> {h(RESEARCH)}</p>
      <p><strong>Languages:</strong> {h(LANGUAGES)}</p>
    </section>
  </main>
</body>
</html>
"""
    (DIST / "cv" / "index.html").write_text(content, encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", action="store_true", help="Also regenerate the matching PDF")
    parser.add_argument("--soffice", default=shutil.which("soffice") or "soffice")
    args = parser.parse_args()
    (DIST / "cv").mkdir(parents=True, exist_ok=True)
    make_docx()
    make_html()
    if args.pdf:
        make_pdf(args.soffice)
