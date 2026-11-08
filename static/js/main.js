const library = document.querySelector('[data-plugin-library]');
if (library) {
  const input = library.querySelector('#plugin-search');
  const cards = [...library.querySelectorAll('[data-plugin]')];
  const buttons = [...library.querySelectorAll('button[data-category]')];
  const params = new URLSearchParams(location.search);
  let category = params.get('category') || '';
  if (!buttons.some(button => button.dataset.category === category)) category = '';
  input.value = params.get('q') || '';
  function filter() {
    const terms = input.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    let count = 0;
    cards.forEach(card => {
      card.hidden = Boolean((category && category !== card.dataset.category) || !terms.every(term => card.dataset.search.toLocaleLowerCase().includes(term)));
      if (!card.hidden) count++;
    });
    buttons.forEach(button => { const active = button.dataset.category === category; button.classList.toggle('active', active); button.setAttribute('aria-pressed', String(active)); });
    library.querySelector('#result-count').textContent = `${count} 个模块`;
    library.querySelector('.empty-state').hidden = count > 0;
    const query = new URLSearchParams();
    if (input.value.trim()) query.set('q', input.value.trim());
    if (category) query.set('category', category);
    history.replaceState(null, '', location.pathname + (query.size ? '?' + query : '') + location.hash);
  }
  input.addEventListener('input', filter);
  buttons.forEach(button => button.addEventListener('click', () => { category = button.dataset.category; filter(); }));
  library.querySelector('#reset-search').addEventListener('click', () => { input.value = ''; category = ''; filter(); input.focus(); });
  document.addEventListener('keydown', event => { if (event.key === '/' && !event.ctrlKey && !event.metaKey && !['INPUT','TEXTAREA','SELECT'].includes(document.activeElement.tagName) && !document.activeElement.isContentEditable) { event.preventDefault(); input.focus(); } });
  filter();
}
