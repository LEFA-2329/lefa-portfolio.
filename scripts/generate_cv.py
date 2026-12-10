"""Regenerate the current two-page, text-selectable CV with ReportLab."""
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether

OUTPUT = Path(__file__).resolve().parents[1] / "dist" / "Lefa-Malatji-CV.pdf"
INK = colors.HexColor("#17212c")
BLUE = colors.HexColor("#304e69")
MUTED = colors.HexColor("#465767")
styles = {
    "name": ParagraphStyle("Name", fontName="Helvetica-Bold", fontSize=27, leading=31, textColor=INK),
    "title": ParagraphStyle("Title", fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=BLUE, spaceAfter=7),
    "contact": ParagraphStyle("Contact", fontName="Helvetica", fontSize=9.5, leading=14, textColor=MUTED),
    "section": ParagraphStyle("Section", fontName="Helvetica-Bold", fontSize=11, leading=15, textColor=BLUE, spaceBefore=15, spaceAfter=6, keepWithNext=True),
    "job": ParagraphStyle("Job", fontName="Helvetica-Bold", fontSize=11, leading=15, textColor=INK, spaceBefore=8, spaceAfter=3, keepWithNext=True),
    "body": ParagraphStyle("Body", fontName="Helvetica", fontSize=10.5, leading=15, textColor=INK, spaceAfter=4),
    "bullet": ParagraphStyle("Bullet", fontName="Helvetica", fontSize=10.5, leading=15, textColor=INK, leftIndent=12, firstLineIndent=-10, spaceAfter=3),
}
story = []
def add(text, style="body"):
    story.append(Paragraph(text, styles[style]))
def section(text):
    add(text.upper(), "section")
def job(title, detail, bullets):
    add(title, "job")
    if detail:
        add(detail, "contact")
    for bullet in bullets:
        add("• " + bullet, "bullet")

add("LEFA LAZY MALATJI", "name")
add("SOFTWARE DEVELOPER | AI &amp; NLP RESEARCHER", "title")
add('Johannesburg, South Africa | +27 69 729 4309 | <link href="mailto:lazylefa@gmail.com">lazylefa@gmail.com</link>', "contact")
add('<link href="https://lefamalatji.co.za">Portfolio</link>  |  <link href="https://github.com/LEFA-2329">GitHub</link>  |  <link href="https://www.linkedin.com/in/lefa-malatji-574984276">LinkedIn</link>', "contact")
section("Professional summary")
add("Software developer building web applications, REST APIs and relational database systems using C#, ASP.NET Core, PHP, JavaScript and PostgreSQL. Lecturer and Module Lead at Rosebank College, MSc Computer Science candidate and published researcher in Sepedi-English natural language processing.")
section("Professional experience")
job("Lecturer and Module Lead | Rosebank College", "Current position", [
    "Teach programming logic, C#, object-oriented programming, software development and relational databases through practical demonstrations and projects.",
    "Prepare lessons and assessments, review student implementations and provide technical feedback and revision support.",
    "Develop and maintain StudyLab to support programming and database practice.",
])
job("Software Developer Intern | Simplifon", "One-year software development role", [
    "Developed and maintained web-based applications.",
    "Developed and managed PostgreSQL databases supporting web applications.",
])
job("Academic Tutor | University of Limpopo", "Three years", [
    "Supported practical learning in Advanced Databases, Web Development and Programming Logic and Design.",
])
section("Technical skills")
add("<b>Software:</b> C#, ASP.NET Core Web API, MVC, PHP, JavaScript, HTML5, CSS3, Bootstrap, REST APIs.")
add("<b>Databases:</b> PostgreSQL, SQL Server, MySQL, SQL, relational design, normalisation, Entity Framework and migrations.")
add("<b>AI and data:</b> Python, TensorFlow/Keras, NLP, FNet, LSTM, mBERT, text preprocessing, BLEU, ROUGE and statistics.")
add("<b>Engineering:</b> Git, GitHub, GitHub Actions, Docker, Swagger, API testing and Agile development.")
story.append(PageBreak())
add("PROJECTS, RESEARCH &amp; EDUCATION", "title")
section("Selected projects")
job('StudyLab | <link href="https://lefamalatji.co.za/learn/">Interactive learning platform</link>', None, [
    "Built an interactive platform with lessons, pseudocode tracing, flowchart generation, quizzes and SQL practice. HTML, CSS and JavaScript.",
])
job('Diopong Primary School | <link href="https://diopong.lefamalatji.co.za/">Live website</link>', None, [
    "Developed a responsive school website with English and Sepedi learning activities for Grades R–7, filters and downloadable worksheets. HTML, CSS, JavaScript and GitHub Pages.",
])
job('Store Hub | <link href="https://github.com/LEFA-2329/Advanced-E-Commerce-Marketplace-Platform">E-commerce application</link>', None, [
    "Built a multi-role platform with product search, personalisation, reporting and a session-aware support chatbot. PHP and PostgreSQL.",
])
job("HelpDeskHub | In development", None, [
    "Developing ticket APIs, user identity and a relational data layer. C#, ASP.NET Core, PostgreSQL and Entity Framework.",
])
section("Research publication")
add("<b>Investigating Data Scarcity and Model Adaptation for Sepedi-English Code-Switching Text-Generation.</b> Lefa L. Malatji and Thipe I. Modipa.")
add("Co-authored published research on low-resource text generation using FNet. Current MSc research examines data scarcity and compares FNet, LSTM and mBERT.")
section("Education")
add("<b>MSc Computer Science</b> | University of Limpopo | 2026–present (in progress)")
add("<b>BSc (Hons) Computer Science</b> | University of Limpopo | 2025")
add("<b>BSc Mathematical Sciences</b> | University of Limpopo | 2021–2024<br/>Majors: Computer Science and Statistics")
section("Languages")
add("Sepedi and English")

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#cad3dc"))
    canvas.line(44, 42, A4[0] - 44, 42)
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(MUTED)
    canvas.drawString(44, 28, "Lefa Malatji | Curriculum vitae")
    canvas.drawRightString(A4[0] - 44, 28, str(doc.page))
    canvas.restoreState()

if __name__ == "__main__":
    SimpleDocTemplate(str(OUTPUT), pagesize=A4, leftMargin=44, rightMargin=44,
                      topMargin=40, bottomMargin=55, title="Lefa Malatji | Curriculum Vitae",
                      author="Lefa Malatji").build(story, onFirstPage=footer, onLaterPages=footer)
