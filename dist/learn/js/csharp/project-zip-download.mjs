// Small uncompressed ZIP writer for trusted source examples. No remote scripts.
export function sourceZip(files) {
  const enc = new TextEncoder(),
    chunks = [],
    directory = [];
  let offset = 0;
  function crc32(bytes) {
    let c = 0xffffffff;
    for (const b of bytes) {
      c ^= b;
      for (let i = 0; i < 8; i++) c = (c >>> 1) ^ (c & 1 ? 0xedb88320 : 0);
    }
    return (c ^ 0xffffffff) >>> 0;
  }
  function header(size) {
    const a = new Uint8Array(size);
    return [a, new DataView(a.buffer)];
  }
  for (const file of files) {
    if (
      !/^[\w.\-\/\[\]]+$/.test(file.name) ||
      file.name.split('/').includes('..') ||
      file.name.startsWith('/')
    )
      throw Error('Invalid source filename');
    const name = enc.encode(file.name),
      data = typeof file.content === 'string' ? enc.encode(file.content) : file.content,
      crc = crc32(data);
    const [local, l] = header(30);
    l.setUint32(0, 0x04034b50, true);
    l.setUint16(4, 20, true);
    l.setUint16(6, 0x800, true);
    l.setUint16(12, 33, true);
    l.setUint32(14, crc, true);
    l.setUint32(18, data.length, true);
    l.setUint32(22, data.length, true);
    l.setUint16(26, name.length, true);
    const [central, c] = header(46);
    c.setUint32(0, 0x02014b50, true);
    c.setUint16(4, 20, true);
    c.setUint16(6, 20, true);
    c.setUint16(8, 0x800, true);
    c.setUint16(14, 33, true);
    c.setUint32(16, crc, true);
    c.setUint32(20, data.length, true);
    c.setUint32(24, data.length, true);
    c.setUint16(28, name.length, true);
    c.setUint32(42, offset, true);
    chunks.push(local, name, data);
    directory.push(central, name);
    offset += 30 + name.length + data.length;
  }
  const directorySize = directory.reduce((n, a) => n + a.length, 0),
    [end, e] = header(22);
  e.setUint32(0, 0x06054b50, true);
  e.setUint16(8, files.length, true);
  e.setUint16(10, files.length, true);
  e.setUint32(12, directorySize, true);
  e.setUint32(16, offset, true);
  return new Blob([...chunks, ...directory, end], { type: 'application/zip' });
}

function wordSource(path, content) {
  const escapeXml = (text) =>
    text.replace(
      /[&<>]/g,
      (character) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' })[character],
    );
  const paragraphs = [
    path,
    'Save the source listing below at the exact path shown above.',
    '',
    ...content.replace(/\r\n?/g, '\n').split('\n'),
  ];
  const body = paragraphs
    .map((line) => {
      const text = line
        .split('\t')
        .map((part) => `<w:t xml:space="preserve">${escapeXml(part)}</w:t>`)
        .join('<w:tab/>');
      return `<w:p><w:pPr><w:spacing w:after="0"/></w:pPr><w:r><w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/></w:rPr>${text}</w:r></w:p>`;
    })
    .join('');
  return sourceZip([
    {
      name: '[Content_Types].xml',
      content:
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>',
    },
    {
      name: '_rels/.rels',
      content:
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>',
    },
    {
      name: 'word/document.xml',
      content: `<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>${body}</w:body></w:document>`,
    },
  ]);
}

export async function projectDocumentZip(files) {
  const guide = {
    name: 'Project-Setup',
    content:
      'Create an empty project folder. Open the numbered Word source listings in order. Each listing begins with the original path. Create any subfolders and save only the source code into the matching file. You can also download each original file directly from the lesson. Once all files are in place, follow the lesson commands for Visual Studio or Docker.',
  };
  const documents = await Promise.all(
    [guide, ...files].map(async (file, index) => ({
      name:
        String(index + 1).padStart(2, '0') +
        '-' +
        file.name.replaceAll('/', '-') +
        '.docx',
      content: new Uint8Array(await wordSource(file.name, file.content).arrayBuffer()),
    })),
  );
  return sourceZip(documents);
}
