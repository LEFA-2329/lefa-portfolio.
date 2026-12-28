"""Build matching PDF and PowerPoint classroom slides for WEDE5020."""

from dataclasses import dataclass
import textwrap

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Pt
from reportlab.pdfgen import canvas

WIDTH = 960
HEIGHT = 540
INK = '15384E'
TEAL = '12655D'
PAPER = 'F5FAFA'
BODY_SIZE = 19
LINE_HEIGHT = 25
MAX_LINES = 15


@dataclass
class Slide:
    unit: str
    title: str
    lines: list[str]
    code: bool = False


def section(slides, unit, title, paragraph, *, code=False):
    width = 77 if code else 84
    lines = []
    for line in paragraph.splitlines():
        lines.extend(textwrap.wrap(
            line, width, replace_whitespace=False, drop_whitespace=not code,
            subsequent_indent='  ' if code else '',
        ) or [''])
    for start in range(0, len(lines), MAX_LINES):
        suffix = ' (continued)' if start else ''
        slides.append(Slide(unit, title + suffix, lines[start:start + MAX_LINES], code))


def teaching_slides(units):
    slides = []
    section(slides, 'WEDE5020', 'Web Development (Introduction)',
            'Build a campus repair café website.\n\n'
            'Use the seven units in order. Read the concept, copy the worked example, '
            'predict the result and try the task before checking its answer. '
            'Use the study guide for further explanation and the workbook for independent practice.')
    for unit in units:
        label = f"Unit {unit['id']} . {unit['title']}"
        section(slides, label, 'Unit goals', unit['goal'])
        for lesson in unit['lessons']:
            topic = f"{label} / {lesson['outcomes']}"
            sections = '\n\n'.join(
                heading + '\n' + explanation for heading, explanation in lesson['sections']
            )
            section(slides, topic, lesson['title'], sections + '\n\n' + lesson['tutorial'][0])
            section(slides, topic, lesson['example'], lesson['code'], code=True)
            section(slides, topic, 'Expected result and practice',
                    lesson['result'] + '\n\nTry it\n' + lesson['task'] + '\n\nHint\n' + lesson['hint'])
            section(slides, topic, 'Worked answer', lesson['solution'], code='\n' in lesson['solution'])
            tutorial = lesson['tutorial']
            for title, items in [('Practice questions', tutorial[1::2]), ('Practice answers', tutorial[2::2])]:
                section(slides, topic, title, '\n\n'.join(
                    f'{number}. {item}' for number, item in enumerate(items, 1)
                ))
        if unit['id'] == 4:
            section(slides, label, 'CSS transitions and animation',
                    'A transition changes a property when state changes. Hover and keyboard focus can start the same transition.\n\n'
                    'A keyframe animation defines stages along a timeline. Use it for a short entrance or progress indicator. Keep text readable with motion disabled.')
            section(slides, label, 'Worked example . A button with motion feedback',
                    '.action {\n  transition: transform 180ms ease;\n}\n'
                    '.action:hover, .action:focus-visible { transform: translateY(-2px); }\n\n'
                    '.notice { animation: enter 240ms ease-out; }\n'
                    '@keyframes enter {\n  from { opacity: 0; transform: translateY(4px); }\n'
                    '  to { opacity: 1; transform: translateY(0); }\n}\n\n'
                    '@media (prefers-reduced-motion: reduce) {\n'
                    '  .action { transition: none; transform: none; }\n'
                    '  .notice { animation: none; }\n}', code=True)
            section(slides, label, 'Practice . Make motion optional',
                    'Add class="action" to a button and class="notice" to its help text. '
                    'Use Tab, then hover, to compare feedback. Enable reduced motion and reload.\n\n'
                    'Expected: the notice remains readable and the button does not move. '
                    'The browser’s keyboard focus outline still appears.')
        section(slides, label, 'Project checkpoint', unit['checkpoint'])
    return slides


def render(units, output):
    return render_slides(
        teaching_slides(units), output, 'WEDE5020', 'Web Development Revision',
        'WEDE5020-Revision.pptx',
    )


def render_slides(slides, output, module, title, deck_name):
    deck = Presentation()
    deck.slide_width, deck.slide_height = Pt(WIDTH), Pt(HEIGHT)
    deck.core_properties.title = module + ' . ' + title
    deck.core_properties.author = 'StudyLab'
    pdf = canvas.Canvas(str(output / (module + '-Revision-Slides.pdf')),
                        pagesize=(WIDTH, HEIGHT), invariant=1)
    pdf.setTitle(deck.core_properties.title)

    for number, item in enumerate(slides, 1):
        if item.title == 'Unit goals':
            destination = f'unit-{number}'
            pdf.bookmarkPage(destination)
            pdf.addOutlineEntry(item.unit, destination)
        slide = deck.slides.add_slide(deck.slide_layouts[6])
        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor.from_string(PAPER)
        pdf.setFillColor('#' + PAPER)
        pdf.rect(0, 0, WIDTH, HEIGHT, fill=1, stroke=0)

        def write(value, x, y, size, colour, *, bold=False, code=False):
            pdf_font = 'Courier' if code else 'Helvetica-Bold' if bold else 'Helvetica'
            while pdf.stringWidth(value, pdf_font, size) > WIDTH - x - 56:
                size -= 0.5
            box = slide.shapes.add_textbox(Pt(x), Pt(y), Pt(WIDTH - x - 48), Pt(size + 5))
            frame = box.text_frame
            frame.margin_left = frame.margin_top = frame.margin_right = frame.margin_bottom = 0
            line = frame.paragraphs[0].add_run()
            line.text = value
            line.font.name = 'Courier New' if code else 'Arial'
            line.font.size = Pt(size)
            line.font.bold = bold
            line.font.color.rgb = RGBColor.from_string(colour)
            pdf.setFont(pdf_font, size)
            pdf.setFillColor('#' + colour)
            pdf.drawString(x, HEIGHT - y - size, value)

        write(item.unit, 54, 29, 13, TEAL, bold=True)
        write(item.title, 54, 53, 29, INK, bold=True)
        for row, line in enumerate(item.lines):
            write(line, 54, 108 + row * LINE_HEIGHT, 16 if item.code else BODY_SIZE,
                  INK, code=item.code)
        write(f'StudyLab . {module}                                               {number} / {len(slides)}',
              54, 505, 12, TEAL)
        pdf.showPage()

    pdf.save()
    deck.save(output / deck_name)
    return len(slides)
