import { beginnerProblems } from './beginner-problems.mjs?v=1';
import { colourCode } from './code-syntax-colours.mjs?v=guided-csharp-50';
import { escapeHTML as escape } from '../programming-logic/pseudocode-parser-and-diagrams.mjs?v=40';

const codeFiles = {
  HTTP: 'requests.http',
  Razor: 'Example.cshtml',
  JSON: 'appsettings.json',
  'SQL Server': 'practice.sql',
  XAML: 'Example.xaml',
  'Project XML': 'Example.csproj',
};

export function beginnerWalkthrough(id) {
  const problems = beginnerProblems[id];
  if (!problems) return '';
  return `<section class="panel cs-walkthrough" aria-label="Small worked examples">
    <h2>Learn it in small steps</h2>
    <p>Read the problem, follow the code and predict the result. Then try the suggested change before moving to the full project.</p>
    <p><strong>Where to try the code.</strong> Console examples each replace Program.cs in a separate modern .NET console project with implicit usings enabled. The other examples show a specific part of the named project, request or file. Use the full lesson for that setup.</p>
    ${problems
      .map(
        ([title, explanation, environment, code, result, practice], index) => `
      <article class="cs-worked-problem">
        <h3>${index + 1}. ${escape(title)}</h3>
        <p>${escape(explanation)}</p>
        <p><strong>${escape(environment)}</strong></p>
        <div class="cs-source-file"><pre tabindex="0" aria-label="${escape(title)} code"><code>${colourCode(code, codeFiles[environment] || 'Example.cs')}</code></pre></div>
        <details><summary>Check the expected result</summary><p>${escape(result)}</p></details>
        <p><strong>Try a change.</strong> ${escape(practice)}</p>
      </article>
    `,
      )
      .join('')}
  </section>`;
}
