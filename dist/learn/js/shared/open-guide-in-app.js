// Public guide URLs still provide readable HTML to the Learning App's guide loader.
(() => {
  const guide = document.currentScript.dataset.guide;
  const section = location.hash.slice(1);
  const route = guide ? '#learning-guide/' + guide + (section ? '/' + section : '') : '';
  location.replace('/learn/' + route);
})();
