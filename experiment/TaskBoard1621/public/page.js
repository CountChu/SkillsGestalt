'use strict';
// Shows each task the server relays from the python kernel as one row, with a filter by status above
// the table and the number of tasks of each status that the kernel counted. Every value is escaped.
// The filter only selects among the rows the kernel gave.
(function (root) {
  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }

  // The statuses of the rows, each once, in the order they first appear, with the name the kernel gave.
  function statusOptions(tasks) {
    const seen = new Map();
    tasks.forEach((t) => { if (!seen.has(t.status)) seen.set(t.status, t.statusLabel); });
    return Array.from(seen, ([status, label]) => ({ status, label }));
  }

  // The rows whose status is the selected one; the empty selection keeps every row.
  function filterRows(tasks, status) {
    if (!status) return tasks.slice();
    return tasks.filter((t) => t.status === status);
  }

  function countText(shown, total) {
    return shown === total ? `共 ${total} 個 task。` : `顯示 ${shown} 個，共 ${total} 個 task。`;
  }

  // One list item for each status that the kernel counted: the icon, its name and the number.
  function countsHtml(counts) {
    return counts.map((c) => `<li>${escapeHtml(c.status)} ${escapeHtml(c.statusLabel)}：${escapeHtml(c.count)}</li>`).join('');
  }

  const api = { escapeHtml, statusOptions, filterRows, countText, countsHtml };
  if (typeof module === 'object' && module.exports) { module.exports = api; return; }

  const doc = root.document;
  let allTasks = [];

  function showMessage(text) {
    const box = doc.getElementById('message');
    box.textContent = text;
    box.hidden = false;
  }

  function renderRows() {
    const status = doc.getElementById('statusFilter').value;
    const rows = filterRows(allTasks, status);
    doc.getElementById('rows').innerHTML = rows.map((t) => '<tr>'
      + `<td class="num">${escapeHtml(t.number)}</td>`
      + `<td>${escapeHtml(t.title)}</td>`
      + `<td class="status">${escapeHtml(t.status)} ${escapeHtml(t.statusLabel)}</td>`
      + '</tr>').join('');
    const count = doc.getElementById('count');
    count.textContent = countText(rows.length, allTasks.length);
    count.hidden = false;
  }

  function render(tasks, counts) {
    allTasks = tasks;
    const list = doc.getElementById('statusCounts');
    list.innerHTML = countsHtml(counts || []);
    list.hidden = false;
    const select = doc.getElementById('statusFilter');
    select.innerHTML = '<option value="">全部</option>' + statusOptions(tasks)
      .map((o) => `<option value="${escapeHtml(o.status)}">${escapeHtml(o.status)} ${escapeHtml(o.label)}</option>`).join('');
    select.addEventListener('change', renderRows);
    doc.getElementById('filterBar').hidden = false;
    doc.getElementById('tasks').hidden = false;
    renderRows();
  }

  root.fetch('./api/tasks')
    .then((r) => r.json())
    .then((answer) => {
      if (!answer.ok) { showMessage(answer.message || '讀不到 task。'); return; }
      render(answer.tasks, answer.counts);
    })
    .catch(() => showMessage('伺服器沒有回應。'));
}(typeof window !== 'undefined' ? window : globalThis));
