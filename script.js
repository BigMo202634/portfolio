const filters = document.querySelectorAll('[data-filter]');
const cards = document.querySelectorAll('[data-category]');
const empty = document.querySelector('#empty-state');
filters.forEach(button => button.addEventListener('click', () => {
  const category = button.dataset.filter;
  let visible = 0;
  filters.forEach(item => { const active = item === button; item.classList.toggle('active', active); item.setAttribute('aria-pressed', String(active)); });
  cards.forEach(card => { const show = category === 'All work' || card.dataset.category === category; card.hidden = !show; if (show) visible++; });
  empty.hidden = visible > 0;
}));
