const API = 'http://localhost:8070';  // FastAPI backend (host port mapped from container port 8000)

// ── Status helper ──
function setStatus(msg, type = '') {
  const el = document.getElementById('status');
  el.textContent = msg;
  el.className = type;
  if (type === 'ok') setTimeout(() => el.textContent = '', 2000);
}

// ── Update stats ──
function updateStats(todos) {
  const done = todos.filter(t => t.done).length;
  document.getElementById('count-total').textContent = todos.length;
  document.getElementById('count-done').textContent  = done;
  document.getElementById('count-left').textContent  = todos.length - done;
}

// ── Load all todos ──
async function loadTodos() {
  try {
    const res   = await fetch(`${API}/todos`);
    const todos = await res.json();
    renderTodos(todos);
    updateStats(todos);
  } catch (e) {
    setStatus('Cannot reach backend. Is it running?', 'error');
  }
}

// ── Render todos ──
function renderTodos(todos) {
  const list = document.getElementById('todo-list');

  if (todos.length === 0) {
    list.innerHTML = `
      <div class="empty">
        <div class="empty-icon">○</div>
        No todos yet. Add one above.
      </div>`;
    return;
  }

  list.innerHTML = todos.map(t => `
    <div class="todo-item" id="item-${t.id}">
      <input type="checkbox" ${t.done ? 'checked' : ''}
             onchange="toggleTodo(${t.id}, this.checked)" />
      <span class="todo-title ${t.done ? 'done' : ''}">${t.title}</span>
      <span class="todo-id">#${t.id}</span>
      <button class="delete-btn" onclick="deleteTodo(${t.id})">✕</button>
    </div>
  `).join('');
}

// ── Add todo ──
async function addTodo() {
  const input = document.getElementById('todo-input');
  const title = input.value.trim();

  if (!title) { setStatus('Please enter a todo.', 'error'); return; }

  try {
    await fetch(`${API}/todos`, {
      method:  'POST',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify({ title })
    });
    input.value = '';
    setStatus('Added!', 'ok');
    loadTodos();
  } catch (e) {
    setStatus('Failed to add todo.', 'error');
  }
}

// ── Toggle done ──
async function toggleTodo(id, done) {
  try {
    await fetch(`${API}/todos/${id}`, {
      method:  'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify({ done })
    });
    loadTodos();
  } catch (e) {
    setStatus('Failed to update todo.', 'error');
  }
}

// ── Delete todo ──
async function deleteTodo(id) {
  try {
    await fetch(`${API}/todos/${id}`, { method: 'DELETE' });
    setStatus('Deleted.', 'ok');
    loadTodos();
  } catch (e) {
    setStatus('Failed to delete todo.', 'error');
  }
}

// ── Enter key to add ──
document.getElementById('todo-input')
  .addEventListener('keydown', e => { if (e.key === 'Enter') addTodo(); });

// ── Init ──
loadTodos();
