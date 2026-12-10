"""Generate the text-selectable PDF CV and matching online CV from shared content."""
from pathlib import Path
from html import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, HRFlowable

DIST = Path(__file__).resolve().parents[1] / "dist"
NAME = "Lefa Lazy Malatji"
TITLE = "Software Developer | Backend & Database Systems | NLP Research"
SUMMARY = (
    "Software developer with professional experience developing web applications and PostgreSQL databases. "
    "Builds REST APIs and database-backed applications using C#, ASP.NET Core, PHP and JavaScript. "
    "Designed and deployed educational web platforms, including StudyLab and Diopong Primary School. "
    "Lecturer and Module Lead at Rosebank College, with a BSc Honours in Computer Science, published NLP research and ongoing MSc studies."
)
LINKS = [
    ("lefamalatji.co.za", "https://lefamalatji.co.za/"),
    ("github.com/LEFA-2329", "https://github.com/LEFA-2329"),
    ("LinkedIn", "https://www.linkedin.com/in/lefa-malatji-574984276"),
]
SKILLS = [
    ("Application development", "C#, ASP.NET Core Web API, MVC, REST APIs, PHP, JavaScript, HTML5, CSS3, Bootstrap"),
    ("Database engineering", "PostgreSQL, SQL Server, MySQL, SQL, relational modelling, normalisation, Entity Framework Core, migrations"),
    ("Engineering tools", "Git, GitHub, GitHub Actions, Docker, Swagger, API testing, Agile"),
    ("AI and data", "Python, TensorFlow/Keras, NLP, text preprocessing, FNet, LSTM, mBERT, BLEU, ROUGE, statistical analysis"),
]
EXPERIENCE = [
    ("Lecturer & Module Lead", "Rosebank College", "Current", [
        "Deliver practical instruction in C#, programming logic, object-oriented programming, ASP.NET and relational databases, with a 19-hour weekly teaching workload.",
        "Design structured lessons, coding demonstrations, project implementation guides and assessments; provide code reviews and constructive technical feedback.",
        "Build and maintain StudyLab, a learning application with programming and SQL tools, to support practical learning and independent revision.",
        "Support assessment moderation, identify outstanding student work and deliver targeted revision sessions.",
    ]),
    ("Software Developer Intern", "Simplifon", "One year", [
        "Developed and maintained web-based applications in a professional development environment.",
        "Developed and managed PostgreSQL databases supporting application functionality.",
    ]),
    ("Academic Tutor", "University of Limpopo", "Three years", [
        "Supported practical learning in Advanced Databases, Web Development and Programming Logic and Design.",
        "Guided students through programming exercises, database concepts and technical problem-solving.",
    ]),
]
PROJECTS = [
    ("StudyLab", "Live educational web application", "JavaScript, HTML, CSS, SQL",
     "https://lefamalatji.co.za/studylab/", [
        "Designed and built a modular learning platform with pseudocode tracing, flowchart generation, quizzes and interactive SQL exercises.",
        "Implemented seven fictional SQL datasets, automatic answer checking, normalisation diagrams and browser-based progress tracking.",
    ]),
    ("HelpDeskHub", "API in development", "C#, ASP.NET Core, PostgreSQL, EF Core, Swagger", None, [
        "Developed REST controllers for departments, users and tickets, backed by a relational PostgreSQL data model.",
        "Integrated ASP.NET Core Identity and Entity Framework migrations; tested endpoints through Swagger.",
    ]),
    ("Store Hub", "Multi-role e-commerce application", "PHP, PostgreSQL",
     "https://github.com/LEFA-2329/Advanced-E-Commerce-Marketplace-Platform", [
        "Built a multi-role marketplace with product search, personalisation, business intelligence reporting and a session-aware support chatbot.",
    ]),
    ("Diopong Primary School", "Live school website", "HTML, CSS, JavaScript, GitHub Pages",
     "https://diopong.lefamalatji.co.za/", [
        "Developed and deployed a responsive school website with a bilingual learning hub and 160 English/Sepedi activities for Grades R–7.",
        "Implemented grade and subject filters, interactive practice and downloadable worksheets with separate answer guidance.",
    ]),
]
PUBLICATION = "Investigating Data Scarcity and Model Adaptation for Sepedi-English Code-Switching Text-Generation."
RESEARCH = (
    "Co-authored published research with Thipe I. Modipa on low-resource code-switched text generation using FNet. "
    "Current MSc research compares FNet, LSTM and mBERT under data-scarcity conditions, covering corpus preparation, training and model evaluation using BLEU and ROUGE."
)
EDUCATION = [
    ("MSc Computer Science", "University of Limpopo", "2026–present (in progress)"),
    ("BSc Honours Computer Science", "University of Limpopo", "2025"),
    ("BSc Mathematical Sciences (Computer Science & Statistics)", "University of Limpopo", "2021–2024"),
]

INK = colors.HexColor("#20262d")
BLUE = colors.HexColor("#274b67")
MUTED = colors.HexColor("#53616d")
LINE = colors.HexColor("#b8c5ce")
styles = {
    "name": ParagraphStyle("Name", fontName="Helvetica-Bold", fontSize=28, leading=32, textColor=INK, spaceAfter=4),
    "title": ParagraphStyle("Title", fontName="Helvetica-Bold", fontSize=11.3, leading=15, textColor=BLUE, spaceAfter=8),
    "contact": ParagraphStyle("Contact", fontName="Helvetica", fontSize=9.2, leading=12.5, textColor=MUTED),
    "section": ParagraphStyle("Section", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=BLUE, spaceBefore=11, spaceAfter=5, keepWithNext=True),
    "job": ParagraphStyle("Job", fontName="Helvetica-Bold", fontSize=10.8, leading=14.2, textColor=INK, spaceBefore=8, spaceAfter=1, keepWithNext=True),
    "meta": ParagraphStyle("Meta", fontName="Helvetica", fontSize=9.1, leading=12.2, textColor=MUTED, spaceAfter=3, keepWithNext=True),
    "body": ParagraphStyle("Body", fontName="Helvetica", fontSize=10.15, leading=13.8, textColor=INK, spaceAfter=4),
    "bullet": ParagraphStyle("Bullet", fontName="Helvetica", fontSize=10.15, leading=13.8, textColor=INK, leftIndent=12, firstLineIndent=-11, spaceAfter=2.5),
}
def make_pdf():
    story = []
    def add(text, style="body"):
        story.append(Paragraph(text, styles[style]))
    def section(text):
        add(escape(text.upper()), "section")
        story.append(HRFlowable(width="100%", thickness=.55, color=LINE, spaceAfter=5))
    def bullets(items):
        for item in items:
            add("• " + escape(item), "bullet")
    add(escape(NAME), "name")
    add(escape(TITLE), "title")
    add('Johannesburg, South Africa  |  +27 69 729 4309  |  <link href="mailto:lazylefa@gmail.com">lazylefa@gmail.com</link>', "contact")
    add("  |  ".join(f'<link href="{url}" color="#274b67">{escape(label)}</link>' for label, url in LINKS), "contact")
    section("Professional profile")
    add(escape(SUMMARY))
    section("Technical expertise")
    for label, value in SKILLS:
        add(f"<b>{escape(label)}:</b> {escape(value)}")
    section("Professional experience")
    for title, employer, date, items in EXPERIENCE:
        add(f"{escape(title)} | {escape(employer)}", "job")
        add(escape(date), "meta")
        bullets(items)
    story.append(PageBreak())
    add("Selected projects &amp; research", "name")
    add("Lefa Lazy Malatji  |  Software Developer", "contact")
    section("Software development projects")
    for name, status, tech, link, items in PROJECTS:
        heading = escape(name)
        if link:
            heading = f'<link href="{link}" color="#274b67">{heading}</link>'
        add(f"{heading} | {escape(status)}", "job")
        add(escape(tech), "meta")
        bullets(items)
    section("Research & publication")
    add("<b>" + escape(PUBLICATION) + "</b>")
    add(escape(RESEARCH))
    section("Education")
    for degree, institution, date in EDUCATION:
        add(f"<b>{escape(degree)}</b> | {escape(date)}<br/>{escape(institution)}")
    add("<b>Languages:</b> Sepedi and English")
    def footer(canvas, doc):
        canvas.saveState()
        canvas.setStrokeColor(LINE)
        canvas.line(42, 40, A4[0] - 42, 40)
        canvas.setFont("Helvetica", 8.5)
        canvas.setFillColor(MUTED)
        canvas.drawString(42, 26, "Lefa Malatji  |  lefamalatji.co.za")
        canvas.drawRightString(A4[0] - 42, 26, f"{doc.page} / 2")
        canvas.restoreState()
    SimpleDocTemplate(str(DIST / "Lefa-Malatji-CV.pdf"), pagesize=A4, leftMargin=42,
                      rightMargin=42, topMargin=35, bottomMargin=49, title=f"{NAME} | Curriculum Vitae",
                      author=NAME).build(story, onFirstPage=footer, onLaterPages=footer)

def make_html():
    def h(text): return escape(text)
    def bullets(items): return "<ul>" + "".join(f"<li>{h(item)}</li>" for item in items) + "</ul>"
    experiences = "".join(f'<article><h3>{h(title)} <span>{h(employer)}</span></h3><p class="meta">{h(date)}</p>{bullets(items)}</article>' for title, employer, date, items in EXPERIENCE)
    projects = "".join(f'<article><h3>{f"""<a href="{link}">{h(name)}</a>""" if link else h(name)} <span>{h(status)}</span></h3><p class="meta">{h(tech)}</p>{bullets(items)}</article>' for name, status, tech, link, items in PROJECTS)
    skills = "".join(f"<dt>{h(label)}</dt><dd>{h(value)}</dd>" for label, value in SKILLS)
    education = "".join(f'<article><h3>{h(degree)}</h3><p class="meta">{h(institution)} · {h(date)}</p></article>' for degree, institution, date in EDUCATION)
    links = " · ".join(f'<a href="{url}">{h(label)}</a>' for label, url in LINKS)
    content = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-src 'none'">
  <title>{h(NAME)} | Curriculum Vitae</title>
  <link rel="stylesheet" href="./cv.css?v=1">
</head>
<body>
  <nav class="cv-nav"><a href="../">Back to portfolio</a><a class="download" href="../Lefa-Malatji-CV.pdf?v=13" download>Download PDF</a></nav>
  <main>
    <header><div class="eyebrow">Curriculum vitae</div><h1>{h(NAME)}</h1><p class="role">{h(TITLE)}</p><p class="contact">Johannesburg, South Africa · <a href="tel:+27697294309">+27 69 729 4309</a> · <a href="mailto:lazylefa@gmail.com">lazylefa@gmail.com</a><br>{links}</p></header>
    <section><h2>Professional profile</h2><p>{h(SUMMARY)}</p></section>
    <section><h2>Technical expertise</h2><dl>{skills}</dl></section>
    <section><h2>Professional experience</h2>{experiences}</section>
    <section><h2>Software development projects</h2>{projects}</section>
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
