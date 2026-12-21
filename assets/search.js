const query = document.querySelector('#query');
const matches = document.querySelector('#matches');
function showTypes() {
  const key = query.value.trim().toLowerCase();
  matches.replaceChildren();
  matches.hidden = !key;
  if (!key) return;
  const results = types.filter(t => t.toLowerCase().includes(key));
  const rank = t => {
    const name = t.split('.').pop().toLowerCase();
    return name === key ? 0 : name.startsWith(key) ? 1 : 2;
  };
  results.sort((a,b) => rank(a) - rank(b) || a.length - b.length);
  for (const type of results.slice(0, 12)) {
    const a = document.createElement('a');
    a.href = 'api/' + encodeURIComponent(type) + '.html';
    a.textContent = type;
    matches.append(a);
  }
  if (!results.length) {
    const help = document.createElement('a');
    help.textContent = 'No matching types. Browse the API by task →';
    help.href = 'guides/reference.html';
    matches.append(help);
  }
}
query.addEventListener('input', showTypes);
query.addEventListener('focus', showTypes);
query.form.onsubmit = e => {
  if (matches.firstChild) { e.preventDefault(); matches.firstChild.click(); }
};
document.addEventListener('keydown', e => {
  if (e.key === '/' && document.activeElement !== query && !e.ctrlKey && !e.metaKey) {
    e.preventDefault(); query.focus();
  }
  if (e.key === 'Escape' && !matches.hidden) {
    query.focus();
    matches.hidden = true;
  }
});
document.addEventListener('click', e => { if (!e.target.closest('.find')) matches.hidden = true; });
