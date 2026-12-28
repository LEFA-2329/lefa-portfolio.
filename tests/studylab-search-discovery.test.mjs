import { runInNewContext } from 'node:vm';
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { courseLessons } from '../dist/learn/js/csharp/course-outline-and-lessons.mjs';
import { companions } from '../scripts/build-module-companions.mjs';
import {
  courseGuides,
  guideCourse,
  showGuideSection,
} from '../dist/learn/js/shared/learning-guides.mjs';
import { searchTopics } from '../scripts/studylab-search-topics.mjs';
const root = new URL('../dist/', import.meta.url);
const read = (path) => readFileSync(new URL(path, root), 'utf8');
const paths = [
  'studylab/',
  'learn/study-packs/',
  'learn/wede5020/',
  ...companions.map(({ slug }) => 'learn/' + slug + '-companion/'),
  ...searchTopics.map((t) => 'learn/' + t.slug + '/'),
  ...courseLessons.map(
    (l) => `learn/${l.unit.startsWith('docker-') ? 'docker' : 'csharp'}/lessons/${l.id}/`,
  ),
];
test('StudyLab permits indexing and public guides are crawlable without JavaScript', () => {
  assert.match(read('learn/index.html'), /name="robots" content="index,follow"/);
  assert.ok(!read('robots.txt').includes('Disallow: /learn'));
  assert.match(read('learn/index.html'), /href="\/studylab\/"/);
  const titles = new Set();
  for (const path of paths) {
    const html = read(path + 'index.html');
    const title = html.match(/<title>(.*?)<\/title>/s)[1].trim();
    assert.ok(!titles.has(title), title);
    titles.add(title);
    assert.ok(!html.includes('noindex'));
    assert.ok(!html.includes('{{dynamic_'));
    assert.match(html, /<h1>/);
    assert.match(html, /name="description"/);
    assert.ok(
      html
        .replace(/\s+/g, ' ')
        .includes(`rel="canonical" href="https://lefamalatji.co.za/${path}"`),
    );
    assert.ok(html.includes('href="/learn/'));
    const schema = html.match(/<script type="application\/ld\+json">(.*?)<\/script>/s)[1];
    assert.equal(JSON.parse(schema).url, 'https://lefamalatji.co.za/' + path);
    assert.ok(
      html.includes('sha256-' + createHash('sha256').update(schema).digest('base64')),
    );
    for (const match of html.matchAll(/(?:href|src)="(\/[^"#?]*)/g)) {
      const target = match[1];
      assert.ok(
        existsSync(
          new URL(target.slice(1) + (target.endsWith('/') ? 'index.html' : ''), root),
        ),
        path + ' -> ' + target,
      );
    }
  }
});
test('sitemap lists all public pages using canonical paths rather than fragment routes', () => {
  const sitemap = read('sitemap.xml');
  assert.ok(!sitemap.includes('#'));
  for (const path of paths)
    assert.ok(
      sitemap.includes('<loc>https://lefamalatji.co.za/' + path + '</loc>'),
      path,
    );
  assert.ok(sitemap.includes('<loc>https://lefamalatji.co.za/</loc>'));
  assert.ok(sitemap.includes('<loc>https://lefamalatji.co.za/services/</loc>'));
});

test('all six module companions cover every lesson and are linked from guides and study packs', () => {
  const courseKeys = ['database', 'intermediate', 'advanced', 'csharp', 'wede', 'docker'];
  const expectedCounts = [18, 27, 11, 29, 19, 7];
  for (const [index, module] of companions.entries()) {
    const id = module.slug + '-companion';
    const href = '/learn/' + id + '/';
    const html = read(href.slice(1) + 'index.html');
    assert.equal(courseGuides[courseKeys[index]][0], id);
    assert.equal(guideCourse(id), courseKeys[index]);
    assert.equal(module.lessons.length, expectedCounts[index]);
    assert.ok(read('learn/study-packs/index.html').includes(href));
    assert.ok(read('studylab/index.html').includes(href));
    for (const lesson of module.lessons) {
      assert.equal(html.split('id="' + lesson.id + '"').length, 2, lesson.id);
    }
    assert.equal((html.match(/<h2>Unit \d+\./g) || []).length, module.units.length);
    assert.ok(html.includes('Show worked answer'), id);
    assert.ok(!html.includes('<p>undefined</p>'), id);
  }
});

test('guide deep links open the target lesson and keep other open lessons in place', () => {
  let focused = false;
  let scrolled = false;
  const other = { id: 'other-lesson', open: true };
  const lesson = {
    id: 'target-lesson',
    open: false,
    matches: (selector) => selector === 'details',
    focus: ({ preventScroll }) => {
      focused = preventScroll;
    },
    scrollIntoView: () => {
      scrolled = true;
    },
  };
  showGuideSection({ querySelectorAll: () => [other, lesson] }, lesson.id);
  assert.ok(other.open && lesson.open);
  assert.equal(lesson.tabIndex, -1);
  assert.ok(focused && scrolled);
});

test('public resource and lesson URLs open in the Learning App and keep their section', () => {
  const script = read('learn/js/shared/open-guide-in-app.js');
  for (const path of paths) {
    const markup = read(path + 'index.html');
    const entry = markup.match(
      /src="\/learn\/js\/shared\/open-guide-in-app.js\?v=1"\s+data-guide="([^"]*)"/,
    );
    assert.ok(entry, path);
    const expected = path.startsWith('learn/')
      ? '/learn/#learning-guide/' +
        path.slice(6, -1).replace('/lessons/', '~') +
        '/example-section'
      : '/learn/';
    let result;
    runInNewContext(script, {
      document: { currentScript: { dataset: { guide: entry[1] } } },
      location: {
        hash: '#example-section',
        replace: (url) => {
          result = url;
        },
      },
    });
    assert.equal(result, expected, path);
  }
});
