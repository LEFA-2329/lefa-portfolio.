import assert from 'node:assert/strict';
import test from 'node:test';
import { bindDiagramFitWidth } from '../dist/learn/js/programming-logic/diagram-fit-width.mjs';

test('fit width toggles the viewport and updates the accessible button state', () => {
  const classes = new Set();
  const attributes = new Map();
  const button = { setAttribute: (name, value) => attributes.set(name, value) };
  const diagram = {
    id: 'chart',
    scrollLeft: 50,
    classList: {
      contains: (name) => classes.has(name),
      toggle(name) {
        if (classes.delete(name)) return false;
        classes.add(name);
        return true;
      },
    },
  };

  bindDiagramFitWidth(button, diagram);
  assert.equal(attributes.get('aria-controls'), 'chart');
  assert.equal(attributes.get('aria-pressed'), 'false');
  button.onclick();
  assert.equal(attributes.get('aria-pressed'), 'true');
  assert.ok(classes.has('fit'));
  assert.equal(diagram.scrollLeft, 0);
  button.onclick();
  assert.equal(attributes.get('aria-pressed'), 'false');
  assert.ok(!classes.has('fit'));
});
