const apiBase = '/api';
let currentPage = 1;
let resultsPerPage = 15;
let totalRecords = 0;

document.addEventListener('DOMContentLoaded', () => {
  fetchRecipes();

  document.getElementById('searchBtn').addEventListener('click', () => {
    currentPage = 1;
    fetchRecipes();
  });

  document.getElementById('resultsPerPage').addEventListener('change', (e) => {
    resultsPerPage = parseInt(e.target.value);
    currentPage = 1;
    fetchRecipes();
  });

  document.getElementById('closeDrawer').addEventListener('click', () => {
    document.getElementById('detailsDrawer').classList.remove('open');
  });
});

async function fetchRecipes() {
  const title = document.getElementById('titleFilter').value.trim();
  const cuisine = document.getElementById('cuisineFilter').value.trim();

  let url = `${apiBase}/recipes?page=${currentPage}&limit=${resultsPerPage}`;
  if (title || cuisine) {
    url = `${apiBase}/recipes/search?`;
    if (title) url += `title=${encodeURIComponent(title)}&`;
    if (cuisine) url += `cuisine=${encodeURIComponent(cuisine)}&`;
  }

  const response = await fetch(url);
  const data = await response.json();

  if (data.data && data.data.length > 0) {
    totalRecords = data.total || data.data.length;
    renderTable(data.data);
    renderPagination();
  } else {
    document.querySelector('#recipeTable tbody').innerHTML =
      `<tr><td colspan="5" style="text-align:center;">No recipes found</td></tr>`;
    document.getElementById('pagination').innerHTML = '';
  }
}

function renderTable(recipes) {
  const tbody = document.querySelector('#recipeTable tbody');
  tbody.innerHTML = '';

  recipes.forEach((r) => {
    const row = document.createElement('tr');
    row.innerHTML = `
      <td>${r.title || '-'}</td>
      <td>${r.cuisine || '-'}</td>
      <td>${renderStars(r.rating)}<span class="rating-text">${r.rating || ''}</span></td>
      <td>${r.total_time || '-'}</td>
      <td>${r.serves || '-'}</td>
    `;
    row.addEventListener('click', () => openDrawer(r));
    tbody.appendChild(row);
  });
}

function renderStars(rating) {
  const stars = Math.round(parseFloat(rating) || 0);
  return '★'.repeat(stars) + '☆'.repeat(5 - stars);
}

function renderPagination() {
  const pagination = document.getElementById('pagination');
  pagination.innerHTML = '';
  const totalPages = Math.ceil(totalRecords / resultsPerPage);
  const range = 2;

  const createButton = (page) => {
    const btn = document.createElement('button');
    btn.classList.add('page-btn');
    btn.textContent = page;
    if (page === currentPage) btn.classList.add('active');
    btn.addEventListener('click', () => {
      currentPage = page;
      fetchRecipes();
    });
    pagination.appendChild(btn);
  };

  if (totalPages <= 1) return;

  createButton(1);
  if (currentPage > range + 2) pagination.appendChild(document.createTextNode('...'));

  const start = Math.max(2, currentPage - range);
  const end = Math.min(totalPages - 1, currentPage + range);
  for (let i = start; i <= end; i++) createButton(i);

  if (currentPage < totalPages - range - 1) pagination.appendChild(document.createTextNode('...'));
  if (totalPages > 1) createButton(totalPages);
}

function openDrawer(recipe) {
  const drawer = document.getElementById('detailsDrawer');
  drawer.classList.add('open');

  const nutrients = JSON.parse(recipe.nutrients || "{}");
  const content = `
    <h2>${recipe.title || ''}</h2>
    <h4>${recipe.cuisine || ''}</h4>
    <p><strong>Description:</strong> ${recipe.description || 'N/A'}</p>
    <p><strong>Total Time:</strong> ${recipe.total_time || 'N/A'}</p>
    <p><strong>Prep Time:</strong> ${recipe.prep_time || 'N/A'}</p>
    <p><strong>Cook Time:</strong> ${recipe.cook_time || 'N/A'}</p>

    <h3>Nutritional Info</h3>
    <table id="nutritionTable">
      ${Object.entries(nutrients).map(([k, v]) =>
        `<tr><td><strong>${k}</strong></td><td>${v}</td></tr>`
      ).join('')}
    </table>
  `;
  document.getElementById('drawerContent').innerHTML = content;
}
