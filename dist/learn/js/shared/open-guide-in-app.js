// Public guide URLs still provide readable HTML to the Learning App's guide loader.
(() => {
  const { guide, route } = document.currentScript.dataset;
  const section = location.hash.slice(1);
  const destination = route || (guide ? 'learning-guide/' + guide : '');
  location.replace('/learn/' + (destination ? '#' + destination + (section ? '/' + section : '') : ''));
})();
