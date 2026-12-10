import { extraElements } from './elements-lab-examples.mjs?v=1';
import { escapeHTML as escape } from '../programming-logic/pseudocode-parser-and-diagrams.mjs?v=40';

function setupLogin(form) {
  const password = form.querySelector('input[type="password"]');
  const toggle = form.querySelector('[aria-controls]');
  const status = form.querySelector('[role="status"]');

  toggle.addEventListener('click', () => {
    const show = password.type === 'password';
    password.type = show ? 'text' : 'password';
    toggle.textContent = show ? 'Hide password' : 'Show password';
  });

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    status.textContent = 'Demo complete. The fields passed browser validation.';
    form.reset();
    password.type = 'password';
    toggle.textContent = 'Show password';
  });
}

const sharedCss = `@media (prefers-reduced-motion: reduce) {
  .el-demo * {
    animation: none !important;
    transition: none !important;
  }
}
.el-demo :focus-visible {
  outline: 3px solid #bf5b15;
  outline-offset: 4px;
}`;

const examples = [
  {
    id: 'buttons',
    title: 'Animated buttons',
    explanation: 'Give hover and keyboard focus the same visual response. Use the pressed state for instant feedback.',
    challenge: 'Reduce the lift to 2px and compare how the button feels with both keyboard and mouse.',
    html: `<div class="el-actions">
  <button class="el-button" type="button">Save changes</button>
  <button class="el-button el-outline" type="button">Cancel</button>
</div>`,
    css: `.el-actions { display: flex; flex-wrap: wrap; gap: 12px; }
.el-button {
  padding: 12px 20px;
  border: 2px solid #075c50;
  border-radius: 10px;
  background: #075c50;
  color: white;
  font: inherit;
  font-weight: 700;
  cursor: pointer;
  transition: transform 180ms ease, box-shadow 180ms ease;
}
.el-outline { background: transparent; color: #075c50; }
.el-button:is(:hover, :focus-visible) {
  transform: translateY(-4px);
  box-shadow: 0 7px 14px #075c5038;
}
.el-button:active { transform: translateY(0); }`,
  },
  {
    id: 'login',
    title: 'Login form',
    explanation: 'Labels and required fields come from HTML. JavaScript reveals the password and handles the practice submission locally.',
    challenge: 'Add a Remember me checkbox with a label. Test the form with Tab and a made-up email and password.',
    html: `<form id="el-login-form" class="el-login-form">
  <h3>Welcome back</h3>
  <p>Practice only. Use made-up details.</p>
  <label for="el-email">Email</label>
  <input id="el-email" type="email" autocomplete="off" required>
  <label for="el-password">Password</label>
  <input id="el-password" type="password" autocomplete="off"
    minlength="8" required>
  <button class="el-reveal" type="button"
    aria-controls="el-password">Show password</button>
  <button class="el-submit" type="submit">Try sign-in</button>
  <p role="status"></p>
</form>`,
    css: `.el-login-form {
  display: grid;
  gap: 9px;
  width: min(100%, 360px);
  padding: 20px;
  border: 1px solid #b8d4ce;
  border-radius: 16px;
  background: white;
  box-sizing: border-box;
  animation: el-form-enter 420ms ease-out;
}
.el-login-form input {
  min-width: 0;
  padding: 10px;
  border: 1px solid #627f79;
  border-radius: 8px;
  color: #162d28;
  background: white;
  font: inherit;
}
.el-login-form button { font: inherit; cursor: pointer; }
.el-reveal { justify-self: start; background: white; color: #075c50; border: 0; }
.el-submit { padding: 10px; border: 0; border-radius: 8px; background: #075c50; color: white; }
@keyframes el-form-enter {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}`,
    setup: setupLogin,
  },
  {
    id: 'card',
    title: 'Feature card',
    explanation: 'Use an article for self-contained content and transition its transform so nearby content stays in place.',
    challenge: 'Change the accent colour and add a second card with a different workshop topic.',
    html: `<article class="el-feature">
  <p class="el-tag">Saturday workshop</p>
  <h3>Repair café</h3>
  <p>Bring a lamp, fan or bicycle and learn how to repair it.</p>
</article>`,
    css: `.el-feature {
  width: min(100%, 340px);
  box-sizing: border-box;
  padding: 20px;
  border: 1px solid #b8d4ce;
  border-radius: 16px;
  background: white;
  transition: transform 220ms ease, box-shadow 220ms ease;
}
.el-feature:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 26px #075c5029;
}
.el-tag { color: #075c50; font-weight: 700; }`,
  },
  {
    id: 'accordion',
    title: 'FAQ accordion',
    explanation: 'The browser handles opening, closing and keyboard interaction through details and summary.',
    challenge: 'Add a second question and test opening it using Space and Enter.',
    html: `<details class="el-faq">
  <summary>What should I bring?</summary>
  <p>Bring the item you want to repair and its charger if needed.</p>
</details>`,
    css: `.el-faq {
  padding: 14px;
  border: 1px solid #a8c9bf;
  border-radius: 10px;
  background: white;
}
.el-faq summary { cursor: pointer; font-weight: 700; }
.el-faq[open] p { animation: el-answer-enter 240ms ease-out; }
@keyframes el-answer-enter {
  from { opacity: 0; transform: translateY(-4px); }
  to { opacity: 1; transform: translateY(0); }
}`,
  },
  {
    id: 'loader',
    title: 'Loading indicator',
    explanation: 'A border and a rotation keyframe create motion. Visible text explains the state when motion is disabled.',
    challenge: 'Change the duration from 800ms to 1500ms. Compare the two speeds.',
    html: `<div class="el-loading" role="status">
  <span class="el-spinner" aria-hidden="true"></span>
  Preview loading indicator
</div>`,
    css: `.el-loading { display: flex; align-items: center; gap: 12px; }
.el-spinner {
  width: 25px;
  height: 25px;
  border: 3px solid #c0dcd4;
  border-top-color: #075c50;
  border-radius: 50%;
  animation: el-spin 800ms linear infinite;
}
@keyframes el-spin { to { transform: rotate(360deg); } }`,
  },
  ...extraElements,
];

const groups = {
  basics: 'Original examples',
  navigation: 'Navigation',
  forms: 'Form controls',
  feedback: 'Feedback and status',
  layout: 'Cards and layout',
  interactive: 'Interactive patterns',
};


const layoutCss = `
.elements-lab-layout {
  --lab-gap: clamp(1rem, 2vw, 1.5rem);
  display: grid;
  grid-template-columns: minmax(15rem, 1fr) minmax(0, 2.2fr);
  align-items: start;
  gap: var(--lab-gap);
  margin-block-start: var(--lab-gap);
}
.elements-lab-nav,
.elements-lab-content,
.elements-lab-source {
  display: grid;
  gap: var(--lab-gap);
  min-width: 0;
}
.elements-lab-nav > *,
.elements-lab-content > *,
.elements-lab-source > * {
  min-width: 0;
  margin: 0;
}
.elements-lab-layout .panel {
  padding: clamp(1rem, 2vw, 1.5rem);
}
.elements-lab-layout details > summary {
  cursor: pointer;
}
.elements-lab-links {
  display: grid;
  gap: 0.625rem;
  margin-block-start: 0.875rem;
}
.elements-lab-links > .button {
  justify-content: flex-start;
  min-height: 44px;
  margin: 0;
  text-align: start;
  white-space: normal;
}
.elements-lab-links > .button:focus-visible {
  outline: 2px solid currentColor;
  outline-offset: 3px;
}
.elements-lab-layout .elements-preview {
  min-width: 0;
  margin-block-start: 1.25rem;
}
.elements-lab-source .wede-lesson {
  min-width: 0;
  margin-block-start: 0.875rem;
  overflow-x: auto;
}
@media (max-width: 64rem) {
  .elements-lab-layout {
    grid-template-columns: minmax(0, 1fr);
  }
  .elements-lab-links {
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 11rem), 1fr));
  }
}
`;

export function renderElementsLab(view, selectedId, highlight) {
  const selected = examples.find((example) => example.id === selectedId) || examples[0];
  const html = '<div class="el-demo">\n' +
    selected.html.split('\n').map((line) => '  ' + line).join('\n') +
    '\n</div>';
  const css = selected.css + '\n\n' + sharedCss;
  const javascript = selected.setup
    ? selected.setup.toString() + '\n\n' + selected.setup.name +
      "(document.querySelector('" + (selected.id === 'login' ? '#el-login-form' : '.el-demo') + "'));"
    : '';
  const code = (label, source, language, open = false) => `
    <details class="panel"${open ? ' open' : ''}>
      <summary>${label}</summary>
      <div class="wede-lesson">${highlight(source, language)}</div>
    </details>`;

  view.innerHTML = `
    <p class="breadcrumb"><a href="#wede">Web Development</a><span>/</span><strong>Elements Lab</strong></p>
    <h1>Elements Lab</h1>
    <p class="lede">Try a component, inspect its code and make the suggested change in VS Code.</p>
    <div class="elements-lab-layout">
      <nav class="elements-lab-nav" aria-label="Elements Lab components">
        <p>${examples.length} components</p>
        ${Object.entries(groups).map(([group, label]) => `
          <details class="panel"${(selected.group || 'basics') === group ? ' open' : ''}>
            <summary>${label}</summary>
            <div class="elements-lab-links">
              ${examples.filter((example) => (example.group || 'basics') === group).map((example) => `
                <a class="button ${example === selected ? '' : 'secondary'}"
                  href="#wede-elements/${example.id}"${example === selected ? ' aria-current="page"' : ''}>
                  ${escape(example.title)}
                </a>`).join('')}
            </div>
          </details>`).join('')}
      </nav>
      <div class="elements-lab-content">
        <section class="panel">
          <h2>${escape(selected.title)}</h2>
          <p>${escape(selected.explanation)}</p>
          <div class="elements-preview">${html}</div>
        </section>
        <section class="elements-lab-source" aria-label="Component source code">
          ${code('HTML', html, 'html', true)}
          ${code('CSS', css, 'css')}
          ${javascript ? code('JavaScript', javascript, 'js') : '<p>Built with HTML and CSS.</p>'}
        </section>
        <section class="panel">
          <h2>Try it yourself</h2>
          <p>${escape(selected.challenge)}</p>
        </section>
      </div>
    </div>`;
  const style = document.createElement('style');
  style.textContent = layoutCss + css;
  view.prepend(style);
  if (selected.setup) selected.setup(view.querySelector(selected.id === 'login' ? '#el-login-form' : '.el-demo'));
}
