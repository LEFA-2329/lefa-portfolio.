"""Publish StudyLab ZIPs as ordered, document-only bundles."""

import argparse
import io
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = ROOT / 'dist/learn/downloads'
CATALOG = ROOT / 'scripts/module-study-packs.json'
DOCUMENT_TYPES = {'.pdf', '.docx'}
TIMESTAMP = (2026, 1, 1, 0, 0, 0)


def archive_bytes(entries):
    output = io.BytesIO()
    with ZipFile(output, 'w') as archive:
        for name, data in entries:
            info = ZipInfo(name, TIMESTAMP)
            info.compress_type = ZIP_DEFLATED
            archive.writestr(info, data)
    return output.getvalue()


def word_document(title, text, *, source=False):
    from docx import Document
    from docx.shared import Pt

    document = Document()
    document.add_heading(title, 0)
    if source:
        document.add_paragraph(f'Create {title} in the project folder. Copy only the source listing below.')
        listing = document.add_paragraph()
        run = listing.add_run(text)
        run.font.name = 'Consolas'
        run.font.size = Pt(9)
    else:
        in_code = False
        for line in text.splitlines():
            if line.startswith('```'):
                in_code = not in_code
            elif in_code:
                paragraph = document.add_paragraph()
                run = paragraph.add_run(line)
                run.font.name = 'Consolas'
                run.font.size = Pt(9)
                paragraph.paragraph_format.space_after = Pt(0)
            elif line.startswith('#'):
                marker, _, heading = line.partition(' ')
                document.add_heading(heading, min(len(marker), 3))
            elif line.strip():
                document.add_paragraph(line)
    output = io.BytesIO()
    document.save(output)
    with ZipFile(output) as package:
        return archive_bytes((name, package.read(name)) for name in package.namelist())


def numbered(entries):
    return [(f'{index:02d}-{name}', data) for index, (name, data) in enumerate(entries, 1)]


def revision_bundle(module):
    resources = module['resources']
    # Keep related PDF and Word editions together, before the next learning activity.
    documents = sorted(
        (resource for resource in resources if Path(resource['file']).suffix in DOCUMENT_TYPES),
        key=lambda resource: next(
            index for index, other in enumerate(resources)
            if Path(other['file']).stem == Path(resource['file']).stem
        ),
    )
    entries = numbered(
        (resource['file'], (DOWNLOADS / 'modules' / resource['file']).read_bytes())
        for resource in documents
    )
    payload = archive_bytes(entries)
    (DOWNLOADS / 'modules' / module['archive']).write_bytes(payload)
    module['archiveBytes'] = len(payload)
    module['archiveDocumentCount'] = len(entries)


def legacy_bundle(path):
    with ZipFile(path) as previous:
        names = previous.namelist()
        if all(Path(name).suffix in DOCUMENT_TYPES for name in names):
            return
        entries = [
            (Path(name).stem + '.docx', word_document(Path(name).stem.replace('-', ' '), previous.read(name).decode('utf-8')))
            for name in names
            if Path(name).suffix in {'.txt', '.md'}
        ]
        if len(entries) != len(names):
            raise ValueError(f'Unexpected entry in {path}')
    path.write_bytes(archive_bytes(numbered(entries)))


def project_bundle():
    source = ROOT / 'scripts/study-packs/wede5020/repair-cafe'
    instructions = (source / 'README.txt').read_text(encoding='utf-8')
    _, _, tasks = instructions.partition('\n\n')
    setup = (
        'Create a repair-cafe folder in VS Code. For each source listing in this ZIP, '
        'create the file at the path printed at the top of the document. Copy only the '
        'listing into that file. Save each file with its original extension. Open index.html '
        'in your browser to test the finished site.\n\n' + tasks
    )
    entries = [('Project-Setup-and-Tasks.docx', word_document('Campus Repair Café', setup))]
    paths = ['index.html', 'css/site.css', 'pages/visit.html', 'pages/directions.html',
             'pages/enquiry.html', 'js/enquiry.js']
    for relative in paths:
        text = (source / relative).read_text(encoding='utf-8')
        entries.append((relative.replace('/', '-').replace('.', '-') + '.docx',
                        word_document(relative, text, source=True)))
    destination = DOWNLOADS / 'web-development/WEDE5020-Repair-Cafe.zip'
    destination.write_bytes(archive_bytes(numbered(entries)))


def verify():
    modules = json.loads(CATALOG.read_text(encoding='utf-8'))
    archives = sorted(DOWNLOADS.rglob('*.zip'))
    for path in archives:
        with ZipFile(path) as archive:
            names = archive.namelist()
            if not names or archive.testzip() or len(names) != len(set(names)):
                raise ValueError(f'Empty, damaged or duplicate entries in {path}')
            for index, name in enumerate(names, 1):
                if Path(name).name != name or not re.fullmatch(rf'{index:02d}-.+\.(pdf|docx)', name):
                    raise ValueError(f'Invalid document name in {path}: {name}')
                data = archive.read(name)
                if name.endswith('.pdf') and not data.startswith(b'%PDF-'):
                    raise ValueError(f'Invalid PDF in {path}: {name}')
                if name.endswith('.docx'):
                    with ZipFile(io.BytesIO(data)) as document:
                        if 'word/document.xml' not in document.namelist() or document.testzip():
                            raise ValueError(f'Invalid Word document in {path}: {name}')
    for module in modules:
        path = DOWNLOADS / 'modules' / module['archive']
        expected = {entry['file'] for entry in module['resources'] if Path(entry['file']).suffix in DOCUMENT_TYPES}
        with ZipFile(path) as archive:
            if ({name.partition('-')[2] for name in archive.namelist()} != expected
                    or len(archive.namelist()) != module['archiveDocumentCount']
                    or path.stat().st_size != module['archiveBytes']):
                raise ValueError(f'Catalogue and archive differ: {path}')
    print(f'Checked {len(archives)} ZIPs across {len(modules)} module study packs.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Validate the published ZIPs without rebuilding')
    if not parser.parse_args().check:
        modules = json.loads(CATALOG.read_text(encoding='utf-8'))
        for module in modules:
            revision_bundle(module)
        for path in sorted((DOWNLOADS / 'modules').glob('*-study-pack.zip')):
            legacy_bundle(path)
        project_bundle()
        CATALOG.write_text(json.dumps(modules, indent=2) + '\n', encoding='utf-8')
    verify()
