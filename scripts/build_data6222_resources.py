"""Build the DATA6222 offline pack from the current online lesson content."""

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


def build_data6222(root, output, paragraph, code, pdf):
    with TemporaryDirectory() as folder:
        data_file = Path(folder) / 'lessons.json'
        subprocess.run(['node', 'scripts/export-database-packs.mjs', str(data_file)],
                       cwd=root, check=True)
        units = json.loads(data_file.read_text(encoding='utf-8'))['intermediate']['units']

    title = 'Database Intermediate . DATA6222'
    guide = [paragraph(title, 'Title'), paragraph('Study guide', 'Heading1'), paragraph(SETUP)]
    questions = [paragraph(title, 'Title'), paragraph('Practice workbook', 'Heading1'),
                 paragraph('Attempt each task before opening the worked answers. ' + SETUP)]
    answers = [paragraph(title, 'Title'), paragraph('Worked answers', 'Heading1'),
               paragraph('Compare your reasoning and expected result to the model answer.')]
    slides = []
    section(slides, 'DATA6222', 'Database Intermediate', SETUP)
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
            guide.extend([paragraph(heading, 'Heading2'), paragraph(environment, 'SmallNote'),
                          paragraph(theory), paragraph('Worked example', 'Heading3'),
                          code(lesson['sampleCode']), paragraph(example['solution'])])
            section(slides, label, heading, environment + '\n\n' + theory)
            section(slides, label, 'Worked example . ' + heading, lesson['sampleCode'], code=True)
            section(slides, label, 'Expected result . ' + heading, example['solution'])
            questions.append(paragraph(heading, 'Heading2'))
            answers.append(paragraph(heading, 'Heading2'))
            for task in lesson['tasks']:
                task_count += 1
                task_label = f"Task {task_count}. {task['title']}"
                questions.extend([paragraph(task_label, 'Heading3'), paragraph(task['prompt']),
                                  paragraph('Hint. ' + task['hint'], 'SmallNote')])
                answers.extend([paragraph(task_label, 'Heading3'), paragraph(task['prompt']),
                                code(task['solution']) if '\n' in task['solution'] else paragraph(task['solution'])])
            task = lesson['tasks'][0]
            section(slides, label, 'Practice . ' + heading, task['prompt'] + '\n\nHint. ' + task['hint'])
            section(slides, label, 'Worked answer . ' + heading, task['solution'],
                    code='\n' in task['solution'])
    setup = root / 'dist/learn/downloads/intermediate/college-setup.sql'
    guide.extend([PageBreak(), paragraph('SQL Server college database setup', 'Heading1'),
                  paragraph(SETUP), code(setup.read_text(encoding='utf-8'))])
    deck = 'DATA6222-Illustrated-Revision.pptx'
    slide_count = render_slides(slides, output, 'DATA6222', 'Database Intermediate Revision', deck)

    resources = []
    for suffix, label, document, detail in [
        ('Study-Guide', 'Study guide', guide, f'{lesson_count} lessons across {len(units)} units'),
        ('Practice-Questions', 'Practice workbook', questions, f'{task_count} tasks'),
        ('Worked-Answers', 'Worked answers', answers, f'{task_count} explained answers'),
    ]:
        filename = f'DATA6222-{suffix}.pdf'
        pages = pdf(filename, document, title + ' . ' + label)
        resources.append(dict(file=filename, label=label, format='PDF',
                              detail=f'{pages} pages . {detail}'))
    resources.extend([
        dict(file=deck, label='Editable revision slides', format='PPTX', detail=f'{slide_count} slides'),
        dict(file='DATA6222-Revision-Slides.pdf', label='Slides for printing', format='PDF',
             detail=f'{slide_count} slides'),
    ])
    for resource in resources:
        resource['bytes'] = (output / resource['file']).stat().st_size
    return dict(slug='data6222', title=title, description='Nine units with worked SQL and design examples.',
                topics=[unit['title'] for unit in units], resources=resources,
                archive='DATA6222-Complete-Free-Revision.zip')
