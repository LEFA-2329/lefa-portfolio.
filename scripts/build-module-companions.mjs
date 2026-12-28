import {
  dbLessons,
  dbUnits,
} from '../dist/learn/js/database/content/introduction-lessons.mjs';
import {
  intermediateLessons,
  intermediateUnits,
} from '../dist/learn/js/database/content/intermediate-lessons.mjs';
import {
  advancedLessons,
  advancedUnits,
} from '../dist/learn/js/database/content/advanced-lessons.mjs';
import {
  courseLessons,
  courseUnits,
  lessonFocus,
  projectBriefs,
} from '../dist/learn/js/csharp/course-outline-and-lessons.mjs';
import {
  lessonGuides,
  lessonPrerequisites,
  unitPracticals,
} from '../dist/learn/js/csharp/learning-path-and-guides.mjs';
import {
  wedeLessons,
  wedeUnits,
} from '../dist/learn/js/web-development/content/course.mjs';
import { tutorials } from '../dist/learn/js/web-development/content/tutorials.mjs';

import { exampleFiles } from '../dist/learn/js/csharp/complete-example-files.mjs';
import { codeParts } from '../dist/learn/js/csharp/step-by-step-code.mjs';

const dockerPractice = {
  'docker-containers': [
    'docker image ls\ndocker ps -a',
    'Find an image and any container created from it. Explain what each list represents.',
    'The image is the reusable package. Each container is a distinct instance with its own state. The container list includes stopped instances when you use -a.',
  ],
  'docker-dotnet-image': [
    'docker build -t studylab-api ./Api',
    'Open Api/Dockerfile. Identify the build stage and the runtime stage.',
    'The SDK stage restores and publishes the project. The runtime stage copies the published output and runs it. This keeps the SDK out of the runtime image.',
  ],
  'docker-cli': [
    'docker compose ps\ndocker image ls',
    'Compare the service names with the image tags. Which command shows whether a service is running?',
    'Compose ps shows service containers and their state. Image ls shows locally available images and tags. Having an image does not mean a service is running.',
  ],
  'docker-compose-stack': [
    'docker compose config --services\ndocker compose up -d --build\ndocker compose ps',
    'List the services and trace one student registration from browser to database.',
    'The browser calls the published MVC site. The site calls the API over the Compose network. The API writes to SQL Server. Check the service state before testing the form.',
  ],
  'docker-networking': [
    'docker compose config --services\ndocker compose ps',
    'Explain why the website uses the API service name inside the stack and a browser uses a published host port.',
    'The Compose network resolves service names for its containers. A host browser reaches the published port. Inside a container, localhost refers to that container.',
  ],
  'docker-volumes': [
    'docker compose down\ndocker compose up -d\ndocker volume ls',
    'In the disposable lab, add one test student, restart the stack with these commands and check the record.',
    'The named volume remains after a normal Compose down. The test record should still appear when SQL Server reconnects to that volume. A volume is not an independent backup.',
  ],
  'docker-monitor-scale': [
    'docker compose ps\ndocker compose logs --tail=25',
    'The website opens but student records are missing. Decide what to inspect first.',
    'Check the website and API logs, then database readiness and the connection settings. Confirm one instance works before considering additional replicas.',
  ],
};

const database = (slug, title, route, intro, units, lessons) => ({
  slug,
  title,
  route,
  intro,
  units,
  lessons,
  format: 'database',
});
const development = (slug, title, course, intro) => ({
  slug,
  title,
  route: course,
  intro,
  format: 'development',
  units: courseUnits.filter((unit) => unit.id.startsWith(course + '-')),
  lessons: courseLessons.filter((lesson) => lesson.unit.startsWith(course + '-')),
});
export const companions = [
  database(
    'data6211',
    'DATA6211 Database Introduction',
    'db',
    'Start with tables, keys and business rules. Draw the relationships and normalise a design before using SQL to answer questions about it.',
    dbUnits,
    dbLessons,
  ),
  database(
    'data6222',
    'DATA6222 Database Intermediate',
    'db-intermediate',
    'Practise joins, constraints, normalisation, indexes, views, batches and stored procedures. Check the stated environment before running a sample. Native examples use SQL Server in SSMS with a disposable practice database.',
    intermediateUnits,
    intermediateLessons,
  ),
  database(
    'advanced-database',
    'Advanced Database',
    'db-advanced',
    'Build on SQL and relational design. Test performance and transaction examples in an isolated SQL Server lab. Hadoop and Hive exercises require their own configured environment.',
    advancedUnits,
    advancedLessons,
  ),
  development(
    'prog6212',
    'PROG6212 C#',
    'csharp',
    'Work through C# language fundamentals before building desktop, web and database projects. Check the project requirements before starting. WPF examples need Windows, and SQL Server examples need a configured database.',
  ),
  {
    slug: 'wede5020',
    title: 'WEDE5020 Web Development',
    route: 'wede',
    format: 'web',
    intro:
      'Build a campus repair café website. Start with the pages visitors need, then add HTML, CSS and JavaScript. Finish by testing responsiveness, accessibility and publication.',
    units: wedeUnits,
    lessons: wedeLessons,
  },
  development(
    'docker',
    'Docker',
    'docker',
    'Start by running a container, then build an image and connect a .NET application to its services. Use a local Docker environment and keep the exercise files together.',
  ),
];

function lessonRenderer(escape) {
  const p = (value) => '<p>' + escape(value) + '</p>';
  const code = (value) => '<pre tabindex="0"><code>' + escape(value) + '</code></pre>';
  const disclosure = (label, content) =>
    '<details><summary>' + escape(label) + '</summary>' + content + '</details>';
  const button = (path, label) =>
    '<a class="button" href="' + escape(path) + '">' + escape(label) + '</a>';
  const sections = (entries) =>
    entries
      .map(([heading, text]) => '<h4>' + escape(heading) + '</h4>' + p(text))
      .join('');
  const task = ({ title, prompt, hint, solution }) =>
    (title ? '<h4>' + escape(title) + '</h4>' : '') +
    p(prompt) +
    (hint ? disclosure('Show hint', p(hint)) : '') +
    disclosure(
      'Show worked answer',
      solution.includes('\n') ? code(solution) : p(solution),
    );

  function databaseLesson(lesson) {
    const { example } = lesson;
    return (
      '<h4>' +
      escape(example.title) +
      '</h4>' +
      p(example.problem) +
      (lesson.environmentLabel ? p(lesson.environmentLabel) : '') +
      (lesson.sampleCode ? code(lesson.sampleCode) : '') +
      disclosure('Check the worked example', p(example.solution)) +
      disclosure(
        'Read the lesson explanations',
        sections(lesson.sections.map(({ heading, text }) => [heading, text])),
      ) +
      '<h4>Practise</h4>' +
      (lesson.tasks?.length ? lesson.tasks : [lesson.task]).map(task).join('') +
      '<div class="actions">' +
      button('/learn/#db-lesson/' + lesson.id, 'Open interactive lesson') +
      '</div>'
    );
  }

  function webLesson(lesson) {
    const tutorial = tutorials[lesson.slug];
    const practice = tutorial
      .slice(1)
      .reduce((items, value, index) => {
        if (index % 2 === 0)
          items.push(task({ prompt: value, solution: tutorial[index + 2] }));
        return items;
      }, [])
      .join('');
    return (
      p('Learning outcomes. ' + lesson.outcomes) +
      '<h4>' +
      escape(lesson.example) +
      '</h4>' +
      code(lesson.code) +
      p(lesson.result) +
      disclosure(
        'Read the lesson explanations',
        sections(lesson.sections) + p(tutorial[0]),
      ) +
      '<h4>Practise</h4>' +
      task({ prompt: lesson.task, hint: lesson.hint, solution: lesson.solution }) +
      disclosure('More practice', practice) +
      '<div class="actions">' +
      button('/learn/#wede-lesson/' + lesson.id, 'Open interactive lesson') +
      '</div>'
    );
  }

  function developmentLesson(lesson, module) {
    const guidance = lessonGuides[lesson.id];
    const docker = dockerPractice[lesson.id];
    const [project, brief, , check] = projectBriefs[lesson.project];
    const prerequisites = lessonPrerequisites[lesson.id] || [];
    const files = exampleFiles[lesson.project];
    const selected =
      files.find((file) => file.name.endsWith('Program.cs')) ||
      files.find((file) => file.name.endsWith('.cs'));
    const parts = selected ? codeParts(selected) : [];
    const excerpt =
      parts.find((part) => part.title !== 'File setup and imports') || parts[0];
    const activities = docker
      ? '<h4>Try these commands</h4>' +
        p('Run from the lesson project folder after following its setup instructions.') +
        code(docker[0]) +
        task({ prompt: docker[1], solution: docker[2] })
      : (() => {
          const [prediction, result, change, changeAnswer, independent, reflection] =
            guidance;
          return (
            (excerpt
              ? disclosure(
                  'Read a project excerpt',
                  p(selected.name + ' . ' + excerpt.title) + code(excerpt.code),
                )
              : '') +
            '<h4>Predict and check</h4>' +
            task({ prompt: prediction, solution: result }) +
            '<h4>Make one change</h4>' +
            task({ prompt: change, solution: changeAnswer }) +
            '<h4>Practise independently</h4>' +
            p(independent) +
            p(reflection)
          );
        })();
    return (
      p(lessonFocus[lesson.id]) +
      (prerequisites.length
        ? p('Study first.') +
          '<ul>' +
          prerequisites
            .map((id) => {
              const prerequisite = courseLessons.find((entry) => entry.id === id);
              return (
                '<li><a href="#' +
                escape(id) +
                '">' +
                escape(prerequisite.title) +
                '</a></li>'
              );
            })
            .join('') +
          '</ul>'
        : '') +
      '<h4>' +
      escape(project) +
      '</h4>' +
      p(brief) +
      disclosure('Before you run the project', p(check)) +
      activities +
      '<div class="actions">' +
      button(
        '/learn/' + module.route + '/lessons/' + lesson.id + '/',
        module.route === 'csharp' ? 'Read two worked examples and the full walkthrough' : 'Read the full walkthrough',
      ) +
      button('/learn/#cs-lesson/' + lesson.id, 'Open lesson and project files') +
      '</div>'
    );
  }

  return {
    p,
    button,
    database: databaseLesson,
    web: webLesson,
    development: developmentLesson,
  };
}

export function buildModuleCompanions(page, escape) {
  const render = lessonRenderer(escape);
  for (const module of companions) {
    const { slug, title, intro, units, lessons, format, route } = module;
    const titleText = title + ' Companion';
    const unitSections = units
      .map((unit, index) => {
        const items = lessons.filter((lesson) => lesson.unit === unit.id);
        const checkpoint = unitPracticals[unit.id];
        const outcomes = Array.isArray(unit.outcomes) ? unit.outcomes : [];
        return `<section class="panel" id="unit-${index + 1}">
        <h2>Unit ${index + 1}. ${escape(unit.title)}</h2>
        ${unit.overview || unit.goal ? render.p(unit.overview || unit.goal) : ''}
        ${outcomes.length ? `<details><summary>Learning goals</summary><ul>${outcomes.map((value) => '<li>' + escape(value) + '</li>').join('')}</ul></details>` : ''}
        ${items.map((lesson) => `<details class="companion-lesson" id="${escape(lesson.id)}"><summary>${escape(lesson.title)}</summary><div class="companion-lesson-content">${render[format](lesson, module)}</div></details>`).join('')}
        ${unit.checkpoint || unit.check ? `<h3>Unit checkpoint</h3>${render.p(unit.checkpoint || unit.check)}` : ''}
        ${checkpoint ? `<details class="companion-lesson"><summary>Unit practical. ${escape(checkpoint[0])}</summary><div class="companion-lesson-content">${checkpoint.slice(1).map(render.p).join('')}</div></details>` : ''}
      </section>`;
      })
      .join('');
    page(
      '/learn/' + slug + '-companion/',
      titleText,
      intro,
      `<div class="module-companion">
        <p class="lede">${escape(intro)}</p>
        <div class="actions">${render.button('/learn/#' + (format === 'development' ? 'cs/' : '') + route, 'Open module')}${render.button('/learn/study-packs/#pack-' + slug, 'Open study pack')}</div>
        <section class="panel"><h2>Choose a unit</h2><p>Read the example, predict the result, then try the task before opening its answer.</p><ol>
          ${units.map((unit, index) => `<li><a href="#unit-${index + 1}">${escape(unit.title)}</a></li>`).join('')}
        </ol></section>
        ${unitSections}
      </div>`,
    );
  }
}
