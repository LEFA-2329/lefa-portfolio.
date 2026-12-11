"""Generate the text-selectable PDF CV and matching online CV from shared content."""
from pathlib import Path
from html import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

DIST = Path(__file__).resolve().parents[1] / "dist"
NAME = "Lefa Lazy Malatji"
TITLE = "Software Developer"
SUMMARY = (
    "Software developer with experience building web applications, REST APIs and relational databases. "
    "Lecturer and Module Lead with a BSc Honours in Computer Science and published NLP research."
)
LINKS = [
    ("lefamalatji.co.za", "https://lefamalatji.co.za/"),
    ("GitHub", "https://github.com/LEFA-2329"),
    ("LinkedIn", "https://www.linkedin.com/in/lefa-malatji-574984276"),
]
SKILLS = [
    ("Development", "C#, ASP.NET Core, REST APIs, JavaScript, PHP, HTML, CSS, Python"),
    ("Databases", "PostgreSQL, SQL Server, MySQL, SQL, Entity Framework Core"),
    ("Tools", "Git, GitHub, Docker, Swagger"),
    ("Machine learning", "NLP, TensorFlow, Keras, FNet, LSTM, mBERT"),
]
EXPERIENCE = [
    ("Lecturer and Module Lead", "Rosebank College", "Current", [
        "Teach programming, C#, ASP.NET and databases; lead modules and develop practical learning resources.",
    ]),
    ("Software Developer Intern", "Simplifon", "One year", [
        "Developed and maintained web applications and PostgreSQL databases.",
    ]),
    ("Academic Tutor", "University of Limpopo", "Three years", [
        "Tutored programming, web development and advanced databases.",
    ]),
]
PROJECTS = [
    ("StudyLab", "Live platform", "JavaScript, HTML, CSS, SQL",
     "https://lefamalatji.co.za/studylab/", [
        "Built an interactive learning platform with pseudocode tracing, flowcharts, quizzes and SQL practice.",
    ]),
    ("HelpDeskHub", "In development", "C#, ASP.NET Core, PostgreSQL",
     None, [
        "Built REST APIs for ticket management, user authentication and database integration.",
    ]),
    ("Store Hub", "E-commerce platform", "PHP, PostgreSQL",
     "https://github.com/LEFA-2329/Advanced-E-Commerce-Marketplace-Platform", [
        "Built a multi-role marketplace with product search, reporting and a support chatbot.",
    ]),
    ("Diopong Primary School", "Live website", "HTML, CSS, JavaScript",
     "https://diopong.lefamalatji.co.za/", [
        "Built and deployed a school website with a bilingual learning hub containing 160 activities.",
    ]),
]
PUBLICATION = "Investigating Data Scarcity and Model Adaptation for Sepedi-English Code-Switching Text-Generation."
RESEARCH = "Co-authored published research on low-resource NLP. MSc research compares FNet, LSTM and mBERT."
EDUCATION = [
    ("MSc Computer Science", "University of Limpopo", "2026 to present (in progress)"),
    ("BSc Honours Computer Science", "University of Limpopo", "2025"),
    ("BSc Mathematical Sciences (Computer Science & Statistics)", "University of Limpopo", "2021 to 2024"),
]

INK = colors.HexColor("#191919")
BLACK = colors.HexColor("#101010")
SILVER = colors.HexColor("#c0c0c0")
MUTED = colors.HexColor("#565656")
styles = {
    "name": ParagraphStyle("Name", fontName="Helvetica-Bold", fontSize=28, leading=32, textColor=colors.white, spaceAfter=4),
    "title": ParagraphStyle("Title", fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=SILVER, spaceAfter=6),
    "contact": ParagraphStyle("Contact", fontName="Helvetica", fontSize=9.2, leading=12.5, textColor=SILVER),
    "section": ParagraphStyle("Section", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=BLACK, spaceBefore=9, spaceAfter=4, keepWithNext=True),
    "job": ParagraphStyle("Job", fontName="Helvetica-Bold", fontSize=10.8, leading=14.2, textColor=INK, spaceBefore=4, spaceAfter=1, keepWithNext=True),
    "meta": ParagraphStyle("Meta", fontName="Helvetica", fontSize=9.1, leading=12.2, textColor=MUTED, spaceAfter=1, keepWithNext=True),
    "project": ParagraphStyle("Project", fontName="Helvetica-Bold", fontSize=10.6, leading=14, textColor=INK),
    "body": ParagraphStyle("Body", fontName="Helvetica", fontSize=10.2, leading=12.8, textColor=INK, spaceAfter=2),
}
def make_pdf():
    story = []
    def add(text, style="body"):
        story.append(Paragraph(text, styles[style]))
    def section(text):
        add(escape(text.upper()), "section")
    add(escape(NAME), "name")
    add(escape(TITLE), "title")
    add('Johannesburg, South Africa, +27 69 729 4309, <link href="mailto:lazylefa@gmail.com">lazylefa@gmail.com</link>', "contact")
    add(", ".join(f'<link href="{url}" color="#c0c0c0">{escape(label)}</link>' for label, url in LINKS), "contact")
    story.append(Spacer(1, 13))
    section("Professional profile")
    add(escape(SUMMARY))
    section("Selected projects")
    project_rows = []
    for name, status, tech, link, items in PROJECTS:
        heading = escape(name)
        if link:
            heading = f'<link href="{link}" color="#191919">{heading}</link>'
        project_rows.append([
            Paragraph(heading, styles["project"]),
            [
                Paragraph(f"{escape(status)}, {escape(tech)}", styles["meta"]),
                Paragraph(escape(items[0]), styles["body"]),
            ],
        ])
    project_table = Table(project_rows, colWidths=[115, 384], hAlign="LEFT")
    project_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (0, -1), 10),
        ("RIGHTPADDING", (1, 0), (1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    story.append(project_table)
    section("Technical skills")
    for label, value in SKILLS:
        add(f"<b>{escape(label)}:</b> {escape(value)}")
    section("Professional experience")
    for title, employer, date, items in EXPERIENCE:
        add(f"{escape(title)} <font name='Helvetica' size='9' color='#565656'>({escape(employer)}, {escape(date)})</font>", "job")
        add(escape(items[0]))
    section("Research & publication")
    add("<b>" + escape(PUBLICATION) + "</b>")
    add(escape(RESEARCH))
    section("Education")
    for degree, institution, date in EDUCATION:
        add(f"<b>{escape(degree)}</b>, {escape(institution)}, {escape(date)}")
    add("<b>Languages:</b> Sepedi and English")
    def page_design(canvas, doc):
        canvas.saveState()
        if doc.page == 1:
            canvas.setFillColor(BLACK)
            canvas.rect(0, A4[1] - 125, A4[0], 125, fill=1, stroke=0)
        canvas.setFont("Helvetica", 8.5)
        canvas.setFillColor(MUTED)
        canvas.drawString(42, 26, "Lefa Malatji, lefamalatji.co.za")
        canvas.restoreState()
    SimpleDocTemplate(str(DIST / "Lefa-Malatji-CV.pdf"), pagesize=A4, leftMargin=42,
                      rightMargin=42, topMargin=30, bottomMargin=42, title=f"{NAME}, Curriculum Vitae",
                      author=NAME).build(story, onFirstPage=page_design, onLaterPages=page_design)

def make_html():
    def h(text): return escape(text)
    def description(items): return "<p>" + h(items[0]) + "</p>"
    experiences = "".join(f'<article><h3>{h(title)}</h3><div class="entry-detail"><p class="meta">{h(employer)}, {h(date)}</p>{description(items)}</div></article>' for title, employer, date, items in EXPERIENCE)
    projects = "".join(f'<article><h3>{f"""<a href="{link}">{h(name)}</a>""" if link else h(name)}</h3><div class="entry-detail"><p class="meta">{h(status)}. {h(tech)}</p>{description(items)}</div></article>' for name, status, tech, link, items in PROJECTS)
    skills = "".join(f"<dt>{h(label)}</dt><dd>{h(value)}</dd>" for label, value in SKILLS)
    education = "".join(f'<article><h3>{h(degree)}</h3><p class="meta">{h(institution)}, {h(date)}</p></article>' for degree, institution, date in EDUCATION)
    links = ", ".join(f'<a href="{url}">{h(label)}</a>' for label, url in LINKS)
    content = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-src 'none'">
  <title>{h(NAME)}, Curriculum Vitae</title>
  <link rel="stylesheet" href="./cv.css?v=4">
</head>
<body>
  <nav class="cv-nav"><a href="../">Back to portfolio</a><a class="download" href="../Lefa-Malatji-CV.pdf?v=16" download>Download PDF</a></nav>
  <main>
    <header><h1>{h(NAME)}</h1><p class="role">{h(TITLE)}</p><p class="contact">Johannesburg, South Africa, <a href="tel:+27697294309">+27 69 729 4309</a>, <a href="mailto:lazylefa@gmail.com">lazylefa@gmail.com</a><br>{links}</p></header>
    <section><h2>Professional profile</h2><p>{h(SUMMARY)}</p></section>
    <section class="entries"><h2>Selected projects</h2>{projects}</section>
    <section><h2>Technical skills</h2><dl>{skills}</dl></section>
    <section class="entries"><h2>Professional experience</h2>{experiences}</section>
    <section><h2>Research &amp; publication</h2><p><strong>{h(PUBLICATION)}</strong></p><p>{h(RESEARCH)}</p></section>
    <section><h2>Education</h2>{education}<p><strong>Languages:</strong> Sepedi and English</p></section>
  </main>
</body>
</html>
"""
    (DIST / "cv" / "index.html").write_text(content, encoding="utf-8")

if __name__ == "__main__":
    make_pdf()
    make_html()
