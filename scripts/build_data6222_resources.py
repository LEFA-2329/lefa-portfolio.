"""Build database offline packs from the current online lesson content."""

import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from reportlab.platypus import PageBreak
from build_wede_slides import render_slides, section

SETUP = (
    'Use a disposable practice database. For native examples, connect to SQL Server in SSMS '
    'and run the college setup listing in the guide before exercises that use Students, Courses '
    'or Enrolments. GO is a batch separator understood by SSMS. For browser exercises, '
    'choose the matching college dataset in StudyLab. The sample may return different rows '
    'on other datasets. Design notation is for paper or diagram work.'
)
ENVIRONMENT = {
    'native': 'SQL Server in SSMS',
    'browser': 'StudyLab SQL workspace with the matching dataset',
    'design': 'Paper or diagram design',
}


def build_database_resources(root, output, paragraph, code, pdf, slug):
    intermediate = slug == 'data6222'
    course = 'intermediate' if intermediate else 'database'
    module = slug.upper()
    subject = 'Database Intermediate' if intermediate else 'Database Introduction'
    setup_note = SETUP if intermediate else (
        'For SQL examples, select the College dataset in the StudyLab SQL workspace and '
        'select PostgreSQL mode. Run data-changing examples in a disposable practice '
        'session. For the design exercises, use the stated business rules to draw tables '
        'and relationships before writing SQL.'
    )
    with TemporaryDirectory() as folder:
        data_file = Path(folder) / 'lessons.json'
        subprocess.run(['node', 'scripts/export-database-packs.mjs', str(data_file)],
                       cwd=root, check=True)
        units = json.loads(data_file.read_text(encoding='utf-8'))[course]['units']

    title = f'{subject} . {module}'
    guide = [paragraph(title, 'Title'), paragraph('Study guide', 'Heading1'), paragraph(setup_note)]
    questions = [paragraph(title, 'Title'), paragraph('Practice workbook', 'Heading1'),
                 paragraph('Attempt each task before opening the worked answers. ' + setup_note)]
    answers = [paragraph(title, 'Title'), paragraph('Worked answers', 'Heading1'),
               paragraph('Compare your reasoning and expected result to the model answer.')]
    slides = []
    section(slides, module, subject, setup_note)
    lesson_count = task_count = 0

    for unit in units:
        label = f"Unit {unit['number']} . {unit['title']}"
        overview = unit['overview'] + '\n\n' + '\n'.join(unit['outcomes'])
        for document in (guide, questions, answers):
            document.extend([PageBreak(), paragraph(label, 'Heading1')])
        guide.append(paragraph(overview))
        section(slides, label, 'Unit goals', overview)
        for lesson in unit['lessons']:
            lesson_count += 1
            heading = lesson['title']
            environment = ENVIRONMENT[lesson['environment']]
            theory = '\n\n'.join(item['text'] for item in lesson['sections'])
            example = lesson['example']
            sample = lesson.get('sampleCode')
            guide.extend([paragraph(heading, 'Heading2'), paragraph(environment, 'SmallNote'),
                          paragraph(theory), paragraph('Worked example', 'Heading3'),
                          paragraph(example['problem'])])
            if sample:
                guide.append(code(sample))
            guide.append(paragraph(example['solution']))
            section(slides, label, heading, environment + '\n\n' + theory)
            section(slides, label, 'Worked example . ' + heading, example['problem'])
            if sample:
                section(slides, label, 'SQL or design listing . ' + heading, sample, code=True)
            section(slides, label, 'Expected result . ' + heading, example['solution'])
            questions.append(paragraph(heading, 'Heading2'))
            answers.append(paragraph(heading, 'Heading2'))
            for task in lesson['tasks']:
                task_count += 1
                task_label = f"Task {task_count}. {task.get('title', 'Practise the lesson')}"
                questions.extend([paragraph(task_label, 'Heading3'), paragraph(task['prompt']),
                                  paragraph('Hint. ' + task['hint'], 'SmallNote')])
                answers.extend([paragraph(task_label, 'Heading3'), paragraph(task['prompt']),
                                code(task['solution']) if '\n' in task['solution'] else paragraph(task['solution'])])
            task = lesson['tasks'][0]
            section(slides, label, 'Practice . ' + heading, task['prompt'] + '\n\nHint. ' + task['hint'])
            section(slides, label, 'Worked answer . ' + heading, task['solution'],
                    code='\n' in task['solution'])
    if intermediate:
        setup = root / 'dist/learn/downloads/intermediate/college-setup.sql'
        guide.extend([PageBreak(), paragraph('SQL Server college database setup', 'Heading1'),
                      paragraph(setup_note), code(setup.read_text(encoding='utf-8'))])
    deck = f'{module}-Illustrated-Revision.pptx'
    slide_count = render_slides(slides, output, module, f'{subject} Revision', deck)

    resources = []
    for suffix, label, document, detail in [
        ('Study-Guide', 'Study guide', guide, f'{lesson_count} lessons across {len(units)} units'),
        ('Practice-Questions', 'Practice workbook', questions, f'{task_count} tasks'),
        ('Worked-Answers', 'Worked answers', answers, f'{task_count} explained answers'),
    ]:
        filename = f'{module}-{suffix}.pdf'
        pages = pdf(filename, document, title + ' . ' + label)
        resources.append(dict(file=filename, label=label, format='PDF',
                              detail=f'{pages} pages . {detail}'))
    resources.extend([
        dict(file=deck, label='Editable revision slides', format='PPTX', detail=f'{slide_count} slides'),
        dict(file=f'{module}-Revision-Slides.pdf', label='Slides for printing', format='PDF',
             detail=f'{slide_count} slides'),
    ])
    for resource in resources:
        resource['bytes'] = (output / resource['file']).stat().st_size
    return dict(slug=slug, title=title, description=f'{len(units)} units with worked SQL and design examples.',
                topics=[unit['title'] for unit in units], resources=resources,
                archive=f'{module}-Complete-Free-Revision.zip')
