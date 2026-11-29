'use strict';
// The page: it fills the lists from the kernel's catalog, sends one conversion, and shows the answer.
// Every value reaches the page through textContent, never as markup.

// Swaps the selected from unit and to unit. Kept apart from the DOM so that a unit test can call it.
function swapSelections(from, to) {
  const was = from.value;
  from.value = to.value;
  to.value = was;
}

if (typeof module !== 'undefined' && module.exports) module.exports = { swapSelections };

if (typeof document !== 'undefined') (function () {
  const $ = (id) => document.getElementById(id);
  const quantity = $('quantity');
  const from = $('from');
  const to = $('to');
  const value = $('value');
  const result = $('result');
  const message = $('message');
  let catalog = [];

  function option(id, text) {
    const o = document.createElement('option');
    o.value = id;
    o.textContent = text;
    return o;
  }

  function fillUnits() {
    const q = catalog.find((x) => x.id === quantity.value);
    from.replaceChildren();
    to.replaceChildren();
    if (!q) return;
    q.units.forEach((u) => {
      from.appendChild(option(u.id, `${u.name} (${u.id})`));
      to.appendChild(option(u.id, `${u.name} (${u.id})`));
    });
    if (q.units.length > 1) to.selectedIndex = 1;
  }

  function show(answer) {
    result.hidden = true;
    message.hidden = true;
    if (answer && answer.ok) {
      result.textContent = answer.text;
      result.hidden = false;
    } else {
      message.textContent = (answer && answer.message) || 'The conversion failed.';
      message.hidden = false;
    }
  }

  async function convert(event) {
    if (event) event.preventDefault();
    try {
      const r = await fetch('./api/convert', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ quantity: quantity.value, value: value.value, from: from.value, to: to.value }),
      });
      show(await r.json());
    } catch (_) {
      show({ ok: false, message: 'The server did not answer.' });
    }
  }

  async function init() {
    try {
      const r = await fetch('./api/units');
      const answer = await r.json();
      if (!answer.ok) return show(answer);
      catalog = answer.quantities;
      catalog.forEach((q) => quantity.appendChild(option(q.id, q.label)));
      fillUnits();
    } catch (_) {
      show({ ok: false, message: 'The server did not answer.' });
    }
  }

  quantity.addEventListener('change', () => { fillUnits(); result.hidden = true; message.hidden = true; });
  $('form').addEventListener('submit', convert);
  $('swap').addEventListener('click', () => { swapSelections(from, to); convert(); });
  init();
})();
