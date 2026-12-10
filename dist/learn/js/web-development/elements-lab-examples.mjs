function dialogDemo(root) {
  const dialog = root.querySelector('dialog');
  root.querySelector('button').addEventListener('click', () => dialog.showModal());
  dialog.querySelector('button').addEventListener('click', () => dialog.close());
}

function toastDemo(root) {
  const message = root.querySelector('output');
  root.querySelector('[data-show]').addEventListener('click', () => {
    message.hidden = false;
    message.textContent = 'Changes saved.';
  });
  root.querySelector('[data-dismiss]').addEventListener('click', () => {
    message.textContent = '';
    message.hidden = true;
  });
}

function counterDemo(root) {
  const input = root.querySelector('textarea');
  const count = root.querySelector('output');
  input.addEventListener('input', () => {
    count.textContent = input.value.length + ' / ' + input.maxLength;
  });
}

function progressDemo(root) {
  const progress = root.querySelector('progress');
  const status = root.querySelector('output');
  root.querySelector('button').addEventListener('click', () => {
    progress.value = progress.value === progress.max ? 0 : Math.min(progress.max, progress.value + 25);
    status.textContent = progress.value + '% complete';
  });
}

export const extraElements = [
  {
    "group": "navigation",
    "id": "menu",
    "title": "Dropdown menu",
    "explanation": "Use a native disclosure for a compact group of choices.",
    "challenge": "Add another link and open the menu using Enter.",
    "html": "<details class=\"el-menu\"><summary>Workshop links</summary><ul><li><a href=\"https://developer.mozilla.org/en-US/docs/Web/HTML\">HTML guide</a></li><li><a href=\"https://developer.mozilla.org/en-US/docs/Web/CSS\">CSS guide</a></li></ul></details>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-menu summary { padding: 12px; background: #d2eee5; border-radius: 8px; cursor: pointer; }\n.el-menu[open] ul { animation: el-rise 250ms ease-out; }"
  },
  {
    "group": "navigation",
    "id": "breadcrumbs",
    "title": "Breadcrumb trail",
    "explanation": "An ordered list communicates the path to the current page.",
    "challenge": "Add a previous level and keep aria-current on the last item.",
    "html": "<nav aria-label=\"Breadcrumb\"><ol class=\"el-trail\"><li><a href=\"https://lefamalatji.co.za/learn/\">StudyLab</a></li><li><a href=\"https://lefamalatji.co.za/learn/#wede\">Web Development</a></li><li aria-current=\"page\">Forms</li></ol></nav>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-trail { display: flex; flex-wrap: wrap; gap: 8px; list-style: none; padding: 0; }\n.el-trail li + li::before { content: '/'; margin-inline-end: 8px; }\n.el-trail a { transition: color 180ms ease; }\n.el-trail a:is(:hover, :focus-visible) { color: #9c3813; }"
  },
  {
    "group": "navigation",
    "id": "pagination",
    "title": "Pagination",
    "explanation": "Keep the current page distinguishable by text and aria-current.",
    "challenge": "Add a fourth page and move the current-page marker.",
    "html": "<nav class=\"el-pages\" aria-label=\"Example pages\"><a href=\"https://lefamalatji.co.za/learn/#wede-unit/1\">Unit 1</a><a href=\"https://lefamalatji.co.za/learn/#wede-unit/2\" aria-current=\"page\">Unit 2</a><a href=\"https://lefamalatji.co.za/learn/#wede-unit/3\">Unit 3</a></nav>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-pages { display: flex; flex-wrap: wrap; gap: 8px; }\n.el-pages a { padding: 8px 12px; border-radius: 8px; transition: background 180ms ease; }\n.el-pages a:is(:hover, :focus-visible, [aria-current]) { background: #d2eee5; color: #174d41; }"
  },
  {
    "group": "navigation",
    "id": "stepper",
    "title": "Checkout steps",
    "explanation": "An ordered list makes sequence clear. Mark the active step with aria-current.",
    "challenge": "Mark Review as the current step and change the highlight.",
    "html": "<ol class=\"el-steps\" aria-label=\"Checkout progress\"><li>Details</li><li aria-current=\"step\">Delivery</li><li>Review</li></ol>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-steps { display: flex; flex-wrap: wrap; gap: 22px; }\n.el-steps li { padding: 6px; }\n.el-steps [aria-current] { border-bottom: 3px solid #08745e; animation: el-rise 300ms ease-out; }"
  },
  {
    "group": "forms",
    "id": "switch",
    "title": "Toggle switch",
    "explanation": "A checkbox supplies keyboard behaviour and checked state. CSS draws the track and thumb.",
    "challenge": "Toggle it with Space and change the travel distance.",
    "html": "<label class=\"el-switch\"><input type=\"checkbox\" role=\"switch\"> Weekly reminders</label>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-switch { display: flex; align-items: center; gap: 10px; }\n.el-switch input { appearance: none; width: 46px; height: 26px; border: 1px solid #607974; border-radius: 20px; background: #dae4e2; cursor: pointer; }\n.el-switch input::before { content: ''; display: block; width: 18px; height: 18px; margin: 3px; border-radius: 50%; background: #28574e; transition: transform 180ms ease; }\n.el-switch input:checked { background: #92d7bd; }\n.el-switch input:checked::before { transform: translateX(19px); }"
  },
  {
    "group": "forms",
    "id": "choice-tiles",
    "title": "Radio choice tiles",
    "explanation": "Controls with the same name allow one selection. The adjacent label text can reflect its state.",
    "challenge": "Add another option and select it with the arrow keys.",
    "html": "<fieldset class=\"el-choices\"><legend>Delivery method</legend><label><input type=\"radio\" name=\"el-delivery\" checked> <span>Collection</span></label><label><input type=\"radio\" name=\"el-delivery\"> <span>Courier</span></label></fieldset>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-choices { display: flex; flex-wrap: wrap; gap: 12px; }\n.el-choices span { display: inline-block; padding: 8px; border-radius: 8px; transition: background 180ms ease; }\n.el-choices input:checked + span { background: #d2eee5; }"
  },
  {
    "group": "forms",
    "id": "floating-label",
    "title": "Floating label field",
    "explanation": "A real label remains available to assistive technology. Focus and a non-empty value move it above the input.",
    "challenge": "Type a name, then move focus away. Adjust the label’s travel distance.",
    "html": "<div class=\"el-floating\"><input id=\"el-display-name\" type=\"text\" placeholder=\" \"><label for=\"el-display-name\">Display name</label></div>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-floating { position: relative; width: min(100%, 300px); }\n.el-floating input { box-sizing: border-box; width: 100%; padding: 20px 12px 8px; border: 1px solid #58756d; border-radius: 8px; background: white; color: #162d28; }\n.el-floating label { position: absolute; top: 13px; left: 12px; font-size: 1rem; color: #28574e; transition: transform 180ms ease; transform-origin: left; }\n.el-floating input:is(:focus, :not(:placeholder-shown)) + label { transform: translateY(-9px) scale(.75); }"
  },
  {
    "group": "forms",
    "id": "range",
    "title": "Range slider",
    "explanation": "A native range input supports pointer and arrow-key input. Accent color styles the filled track.",
    "challenge": "Change the step to 10, then test left and right arrows.",
    "html": "<label class=\"el-range\">Preview volume <input type=\"range\" min=\"0\" max=\"100\" value=\"40\" step=\"5\"></label>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-range { display: grid; gap: 10px; max-width: 300px; }\n.el-range input { width: 100%; accent-color: #08745e; transition: filter 180ms ease; }\n.el-range input:is(:hover, :focus-visible) { filter: saturate(1.7); }"
  },
  {
    "group": "forms",
    "id": "counter",
    "title": "Character counter",
    "explanation": "The input event updates the displayed count as you type. The browser enforces maxlength.",
    "challenge": "Change the limit to 80 and update the starting count.",
    "html": "<div class=\"el-counter\"><label for=\"el-note\">Repair note</label><textarea id=\"el-note\" maxlength=\"60\" rows=\"3\"></textarea><output for=\"el-note\" aria-live=\"off\">0 / 60</output></div>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-counter { display: grid; gap: 8px; max-width: 360px; }\n.el-counter textarea { border: 1px solid #627f79; border-radius: 8px; padding: 10px; font: inherit; transition: border-color 180ms ease; }\n.el-counter textarea:focus { border-color: #08745e; }\n.el-counter output { justify-self: end; }",
    "setup": counterDemo
  },
  {
    "group": "feedback",
    "id": "alert",
    "title": "Inline alert",
    "explanation": "Use a heading and text to explain the alert. Colour reinforces its meaning.",
    "challenge": "Create a success variant and give it a distinct heading.",
    "html": "<aside class=\"el-alert\" aria-label=\"Workshop notice\"><strong>Venue changed</strong><p>Saturday’s session has moved to Room 12.</p></aside>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-alert { padding: 12px 16px; border-radius: 8px; border-inline-start: 5px solid #9c3813; background: #fff0de; color: #66290d; animation: el-rise 320ms ease-out; }"
  },
  {
    "group": "feedback",
    "id": "toast",
    "title": "Toast notification",
    "explanation": "A status message can announce a result without moving keyboard focus.",
    "challenge": "Change the confirmation text and try the Dismiss control.",
    "html": "<button type=\"button\" data-show>Save sample</button> <button type=\"button\" data-dismiss>Dismiss</button><div role=\"status\"><output hidden></output></div>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-demo output:not([hidden]) { display: block; margin-top: 10px; }\n.el-demo output:not([hidden]):not(:empty) { padding: 10px 14px; border-radius: 8px; background: #d2eee5; animation: el-rise 220ms ease-out; }",
    "setup": toastDemo
  },
  {
    "group": "feedback",
    "id": "progress",
    "title": "Progress bar",
    "explanation": "Use progress for task completion. Keep a text status alongside the bar.",
    "challenge": "Change the increment to 10 and test what happens after 100%.",
    "html": "<label class=\"el-progress\">Upload demo <progress value=\"25\" max=\"100\"></progress></label><button type=\"button\">Advance progress</button> <output>25% complete</output>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-progress { display: grid; gap: 8px; max-width: 360px; margin-bottom: 12px; animation: el-rise 260ms ease-out; }\n.el-progress progress { width: 100%; height: 18px; accent-color: #08745e; }",
    "setup": progressDemo
  },
  {
    "group": "feedback",
    "id": "skeleton",
    "title": "Skeleton placeholder",
    "explanation": "Placeholder shapes show the layout of content while it loads. Keep a readable loading label.",
    "challenge": "Change the bar widths to match a card title and two lines.",
    "html": "<p>Loading workshop details…</p><div class=\"el-skeleton\" aria-hidden=\"true\"><span></span><span></span><span></span></div>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-skeleton { display: grid; gap: 8px; max-width: 330px; }\n.el-skeleton span { height: 15px; border-radius: 6px; background: #b9d5ce; animation: el-pulse 700ms ease-in-out 4 alternate; }\n.el-skeleton span:first-child { width: 55%; }\n.el-skeleton span:last-child { width: 75%; }\n@keyframes el-pulse { to { opacity: .45; } }"
  },
  {
    "group": "feedback",
    "id": "tooltip",
    "title": "Tooltip",
    "explanation": "Keep the control label visible and show extra help when it has focus or hover.",
    "challenge": "Test with Tab. Rewrite the help text so it fits on one line.",
    "html": "<span class=\"el-tooltip\"><button type=\"button\" aria-describedby=\"el-shipping-help\">Shipping info</button><span id=\"el-shipping-help\" role=\"tooltip\">Collection is free.</span></span>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-tooltip { display: inline-grid; gap: 5px; }\n.el-tooltip [role=tooltip] { padding: 6px 10px; background: #184239; color: white; border-radius: 5px; opacity: 0; transition: opacity 180ms ease; }\n.el-tooltip:is(:hover, :focus-within) [role=tooltip] { opacity: 1; }"
  },
  {
    "group": "layout",
    "id": "pricing",
    "title": "Pricing cards",
    "explanation": "Grid lets cards reflow when the preview becomes narrow.",
    "challenge": "Add a third option and test it at phone width.",
    "html": "<div class=\"el-prices\"><article><h3>Student</h3><p>R49 per month</p></article><article><h3>Team</h3><p>R149 per month</p></article></div>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-prices { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 135px), 1fr)); gap: 12px; }\n.el-prices article { padding: 14px; background: white; border-radius: 12px; transition: transform 180ms ease; }\n.el-prices article:hover { transform: translateY(-4px); }"
  },
  {
    "group": "layout",
    "id": "hero",
    "title": "Hero banner",
    "explanation": "A short heading, clear description and one link give visitors a useful next step.",
    "challenge": "Change the gradient and add a clearer link label.",
    "html": "<section class=\"el-hero\"><h3>Repair before you replace</h3><p>Visit a campus repair café this Saturday.</p><a href=\"https://lefamalatji.co.za/learn/#wede-portfolio\">Explore the sample project</a></section>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-hero { padding: 20px; border-radius: 12px; background: linear-gradient(120deg, #113f35, #236b5a); color: white; animation: el-rise 360ms ease-out; }\n.el-hero h3, .el-hero a { color: white; }\n.el-hero a { text-underline-offset: 3px; }"
  },
  {
    "group": "layout",
    "id": "table",
    "title": "Responsive data table",
    "explanation": "Keep table semantics and let a wrapper scroll if the columns need more room.",
    "challenge": "Add a Thursday row, then test the wrapper on a narrow screen.",
    "html": "<div class=\"el-table\" tabindex=\"0\" role=\"region\" aria-label=\"Workshop timetable\"><table><caption>Workshop timetable</caption><thead><tr><th scope=\"col\">Day</th><th scope=\"col\">Topic</th></tr></thead><tbody><tr><th scope=\"row\">Tuesday</th><td>CSS layout</td></tr><tr><th scope=\"row\">Friday</th><td>Form validation</td></tr></tbody></table></div>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-table { overflow-x: auto; animation: el-rise 250ms ease-out; }\n.el-table table { border-collapse: collapse; width: 100%; }\n.el-table :is(td, th) { padding: 8px 12px; border: 1px solid #a8c9bf; text-align: left; }\n.el-table thead { background: #d2eee5; }"
  },
  {
    "group": "layout",
    "id": "avatar",
    "title": "Avatar group",
    "explanation": "Initials represent team members without downloading images. The names remain available to screen readers.",
    "challenge": "Add another member and change the amount of overlap.",
    "html": "<ul class=\"el-avatars\" aria-label=\"Workshop team\"><li aria-label=\"Naledi\">N</li><li aria-label=\"Thabo\">T</li><li aria-label=\"Amina\">A</li></ul>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-avatars { display: flex; list-style: none; padding: 0; }\n.el-avatars li { display: grid; place-items: center; width: 42px; height: 42px; border: 2px solid white; border-radius: 50%; background: #146654; color: white; transition: transform 180ms ease; }\n.el-avatars li + li { margin-inline-start: -8px; }\n.el-avatars li:hover { transform: translateY(-5px); }"
  },
  {
    "group": "interactive",
    "id": "dialog",
    "title": "Modal dialog",
    "explanation": "showModal opens a native dialog and manages focus. Escape closes it.",
    "challenge": "Add a heading inside the dialog and reference it with aria-labelledby.",
    "html": "<div class=\"el-dialog-demo\"><button type=\"button\">Open details</button><dialog aria-label=\"Workshop details\"><p>Bring your laptop and charger.</p><button type=\"button\">Close details</button></dialog></div>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-dialog-demo dialog { max-width: min(90vw, 360px); border: 1px solid #a8c9bf; border-radius: 14px; padding: 20px; background: white; color: #162d28; }\n.el-dialog-demo dialog[open] { animation: el-rise 220ms ease-out; }\n.el-dialog-demo dialog::backdrop { background: #112d28aa; }",
    "setup": dialogDemo
  },
  {
    "group": "interactive",
    "id": "flip",
    "title": "Flip card",
    "explanation": "A disclosure provides the control. A short rotation introduces the revealed answer.",
    "challenge": "Replace the question and change the rotation to 35 degrees.",
    "html": "<details class=\"el-flip\"><summary>Reveal the CSS answer</summary><p>Flexbox arranges items along a main axis.</p></details>",
    "css": "@keyframes el-rise { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: translateY(0); } }\n.el-flip { max-width: 320px; border-radius: 12px; padding: 14px; background: #d2eee5; }\n.el-flip summary { cursor: pointer; }\n.el-flip[open] p { animation: el-flip-in 360ms ease-out; }\n@keyframes el-flip-in { from { transform: perspective(400px) rotateX(-70deg); opacity: 0; } to { transform: perspective(400px) rotateX(0); opacity: 1; } }"
  }
];
