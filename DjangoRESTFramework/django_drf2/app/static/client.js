const results = document.querySelector('#results');
const status = document.querySelector('#status');
const search = document.querySelector('#search');
const sectionLabels = {
  artists: 'Исполнители',
  albums: 'Альбомы',
  tracks: 'Треки',
  genres: 'Жанры'
};
let requestNumber = 0;
let currentItems = [];
let currentPath = 'artists/';

function getItems(data) {
  if (Array.isArray(data)) return { items: data, total: data.length };
  if (data && Array.isArray(data.results)) return { items: data.results, total: data.count ?? data.results.length };
  return { items: data ? [data] : [], total: data ? 1 : 0 };
}

async function load(path) {
  const currentRequest = ++requestNumber;
  currentPath = path;
  status.className = 'status';
  status.textContent = 'Загрузка…';
  results.replaceChildren();
  const section = path.split('/')[0];
  const label = sectionLabels[section] || 'Каталог';
  document.querySelector('#breadcrumb-section').textContent = label;
  document.querySelector('#page-title').textContent = label;
  document.querySelector('#list-title').firstChild.textContent = 'Все ' + label.toLowerCase() + ' ';
  document.querySelectorAll('.nav-item').forEach(button => button.classList.toggle('active', button.dataset.section === section));
  try {
    const response = await fetch('/api/v1/' + path, { headers: { Accept: 'application/json' } });
    if (!response.ok) throw new Error('Ошибка сервера: ' + response.status);
    const data = await response.json();
    if (currentRequest !== requestNumber) return;
    currentItems = getItems(data).items;
    renderItems(path);
  } catch (error) {
    if (currentRequest !== requestNumber) return;
    status.className = 'status error';
    status.textContent = 'Не удалось загрузить данные. ' + error.message;
  }
}

function renderItems(path) {
  const section = path.split('/')[0];
  const query = search.value.trim().toLocaleLowerCase('ru');
  const filteredItems = currentItems.filter(item => !query || JSON.stringify(item).toLocaleLowerCase('ru').includes(query));
  document.querySelector('#list-count').textContent = filteredItems.length === currentItems.length
    ? '· ' + currentItems.length
    : '· ' + filteredItems.length + ' из ' + currentItems.length;
  status.className = 'status';
  status.textContent = filteredItems.length
    ? 'Записей: ' + currentItems.length
    : query ? 'По вашему запросу ничего не найдено.' : 'Записей пока нет.';
  results.replaceChildren();
  if (!filteredItems.length) {
    const empty = document.createElement('p');
    empty.className = 'empty-state';
    empty.textContent = query ? 'Попробуйте изменить поисковый запрос.' : 'В этом разделе пока нет записей.';
    results.append(empty);
    return;
  }
  filteredItems.forEach(item => renderItem(item, path, section));
}

function displayValue(value) {
  if (Array.isArray(value)) return value.map(displayValue).join(', ');
  if (value && typeof value === 'object') return value.name || value.title || JSON.stringify(value);
  return String(value);
}

function renderItem(item, path, section) {
  const card = document.createElement('article');
  card.className = 'card';
  const cover = document.createElement('div');
  cover.className = 'card-cover';
  const disc = document.createElement('span');
  disc.textContent = section === 'tracks' ? '♫' : '◎';
  cover.append(disc);
  card.append(cover);
  const body = document.createElement('div');
  body.className = 'card-body';
  const category = document.createElement('span');
  category.className = 'card-type';
  category.textContent = sectionLabels[section] || 'Запись';
  body.append(category);
  const title = document.createElement('strong');
  title.textContent = item.name || item.title || 'Запись';
  body.append(title);
  const details = document.createElement('dl');
  details.className = 'card-details';
  Object.entries(item)
    .filter(([key, value]) => !['id', 'name', 'title'].includes(key) && value !== null && value !== '')
    .slice(0, 4)
    .forEach(([key, value]) => {
      const row = document.createElement('div');
      const term = document.createElement('dt');
      term.textContent = key.replaceAll('_', ' ');
      const description = document.createElement('dd');
      description.textContent = displayValue(value);
      row.append(term, description);
      details.append(row);
    });
  if (details.childElementCount) body.append(details);
  if (item.id && path === section + '/') {
    const actions = {
      artists: [['Подробнее', ''], ['Альбомы', 'albums/'], ['Треки', 'tracks/']],
      albums: [['Подробнее', ''], ['Треки', 'tracks/']],
      tracks: [['Подробнее', '']],
      genres: [['Треки', 'tracks/']]
    };
    const actionList = document.createElement('div');
    actionList.className = 'card-actions';
    actions[section].forEach(([label, suffix]) => {
      const button = document.createElement('button');
      button.textContent = label;
      button.addEventListener('click', () => load(section + '/' + item.id + '/' + suffix));
      actionList.append(button);
    });
    body.append(actionList);
  }
  card.append(body);
  results.append(card);
}

document.querySelectorAll('nav button').forEach(button => {
  button.addEventListener('click', () => {
    load(button.dataset.section + '/');
  });
});

search.addEventListener('input', () => renderItems(currentPath));
document.querySelector('#refresh-button').addEventListener('click', () => {
  load(currentPath);
  loadCounts();
});

async function loadCounts() {
  await Promise.all(Object.keys(sectionLabels).map(async section => {
    try {
      const response = await fetch('/api/v1/' + section + '/', { headers: { Accept: 'application/json' } });
      if (!response.ok) return;
      const { total } = getItems(await response.json());
      document.querySelector('#count-' + section).textContent = total;
    } catch (error) {
      document.querySelector('#count-' + section).textContent = '—';
    }
  }));
}

if (window.location.protocol === 'file:') {
  status.className = 'status error';
  status.textContent = 'Откройте клиент через Django, чтобы загрузить данные API: ';
  const link = document.createElement('a');
  link.href = 'http://127.0.0.1:8000/static/client.html';
  link.textContent = link.href;
  status.append(link);
} else {
  load('artists/');
  loadCounts();
}