// Fit the diagram viewport without changing the original SVG or its exports.
export function bindDiagramFitWidth(button, diagram) {
  button.setAttribute('aria-controls', diagram.id);
  button.setAttribute('aria-pressed', String(diagram.classList.contains('fit')));
  button.onclick = () => {
    const fitted = diagram.classList.toggle('fit');
    button.setAttribute('aria-pressed', String(fitted));
    diagram.scrollLeft = 0;
  };
}

export function bindCompanionDiagramFitWidth(root) {
  for (const button of root.querySelectorAll('[data-prld-diagram-fit]')) {
    bindDiagramFitWidth(button, button.nextElementSibling);
    button.hidden = false;
  }
}
