// Balance slider: moves the seam between the left-brain and right-brain layers.
// The page works without this script; the seam simply stays in the middle.
(function () {
  'use strict';

  var stage = document.getElementById('stage');
  var range = document.getElementById('balance');
  if (!stage || !range) return;
  document.documentElement.classList.add('js');

  var touched = false;
  var frame = 0;

  function describe(pct) {
    if (pct === 50) return 'Evenly balanced';
    return pct > 50
      ? pct + ' percent left brain'
      : (100 - pct) + ' percent right brain';
  }

  function setBalance(pct) {
    stage.style.setProperty('--p', (pct / 100).toFixed(4));
  }

  function onInput() {
    touched = true;
    cancelAnimationFrame(frame);
    var pct = Number(range.value);
    setBalance(pct);
    range.setAttribute('aria-valuetext', describe(pct));
  }

  range.addEventListener('input', onInput);
  range.addEventListener('change', onInput);

  // One opening move: the seam eases in from the left to hint that it can be dragged.
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce) return;

  var from = 38;
  var to = 50;
  var duration = 1100;
  var start = 0;

  function step(now) {
    if (touched) return;
    if (!start) start = now;
    var k = Math.min(1, (now - start) / duration);
    var eased = k === 1 ? 1 : 1 - Math.pow(2, -10 * k);
    setBalance(from + (to - from) * eased);
    if (k < 1) frame = requestAnimationFrame(step);
  }

  setBalance(from);
  frame = requestAnimationFrame(step);
})();
