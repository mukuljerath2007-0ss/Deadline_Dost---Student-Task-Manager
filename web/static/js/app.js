const $ = s => document.querySelector(s);
let tasks = [], selected = null, view = "all", filter = "All";

function popup(title, message) {
  const d = $("dialog");
  d.querySelector("h3").textContent = title;
  d.querySelector("p").textContent = message;
  d.showModal();
  return new Promise(done => d.addEventListener("close", done, { once: true }));
}

async function api(url, method = "GET", data) {
  try {
    const r = await fetch(url, { method, cache: "no-store",
      headers: data ? { "Content-Type": "application/json" } : {},
      body: data && JSON.stringify(data) });
    const out = await r.json();
    if (r.ok) return out;
    popup(out.title || "Error", out.error || "The request failed.");
  } catch {
    popup("Error", "Cannot reach the server. Check that app.py is running.");
  }
  return null;
}

// Text is set with textContent, so task names can never run as HTML
function item(tag, text, id) {
  const el = document.createElement(tag);
  el.textContent = text;
  if (id) {
    el.dataset.id = id;
    el.tabIndex = 0;
    el.classList.toggle("selected", id === selected);
  }
  return el;
}

const pending = t => t.status === "Pending" && t.days !== null;
const views = {
  all: [t => true, t => t.days === null ? "No deadline assigned" : t.days > 0 ? `${t.days} days left`
        : t.days === 0 ? "Due Today" : `${-t.days} days overdue`],
  upcoming: [t => pending(t) && t.days > 0 && t.days <= 7, () => "Upcoming"],
  overdue: [t => pending(t) && t.days < 0, () => "Overdue"],
  today: [t => pending(t) && t.days === 0, () => "Due Today"],
  reminders: [t => pending(t) && t.days >= 0 && t.days <= 7]
};

function render() {
  const count = f => tasks.filter(f).length;
  $("#total").textContent = tasks.length;
  $("#pending").textContent = count(t => t.status === "Pending");
  $("#completed").textContent = count(t => t.status === "Completed");
  $("#overdue").textContent = count(views.overdue[0]);

  const next = tasks.filter(t => pending(t) && t.days >= 0).sort((a, b) => a.days - b.days).slice(0, 5);
  $("#upcoming").replaceChildren(...(next.length
    ? next.map(t => item("li", `${t.task_name} - ${t.deadline}`))
    : [item("li", "No upcoming deadlines.")]));

  const done = tasks.length ? Math.round(count(t => t.status === "Completed") / tasks.length * 100) : 0;
  $("#progress").value = done;
  $("#percent").textContent = done + "%";
  const q = $("#search").value.trim().toLowerCase();
  $("#task-list").replaceChildren(...tasks.filter(t => `${t.task_name} ${t.subject}`.toLowerCase().includes(q))
    .map(t => item("li", `${t.task_name} - ${t.subject} [${t.priority}]`, t.id)));

  const [match, label] = views[view];
  $("#deadline-list").replaceChildren(...tasks.filter(match).map(t =>
    item("li", label ? `${t.task_name} - ${label(t)}` : `Reminder: ${t.task_name}`)));

  $("#rows").replaceChildren(...tasks.filter(t => filter === "All" || t.status === filter).map(t => {
    const tr = item("tr", "", t.id);
    tr.append(...[t.id, t.task_name, t.subject, t.deadline || "Not assigned", t.status].map(v => item("td", v)));
    return tr;
  }));
}

async function load() {
  const data = await api("/api/tasks");
  if (data) { tasks = data; render(); }
  return !!data;
}

function show(page) {
  document.querySelectorAll("section").forEach(s => s.classList.toggle("active", s.id === page));
  selected = null;
  history.replaceState(null, "", "#" + page);
  load();
  loadProfile();
}

async function loadProfile() {
  const p = await api("/api/profile");
  if (!p) return;
  for (const [k, v] of Object.entries(p)) $("#profile-form").elements[k].value = v;
  $("#welcome").textContent = p.name ? `Welcome, ${p.name}` : "Welcome to Deadline Dost";
  $("#avatar").textContent = (p.name || "?")[0].toUpperCase();
}

$("#search").oninput = () => { selected = null; render(); };
$("#profile-form").onsubmit = async e => {
  e.preventDefault();
  if (await api("/api/profile", "POST", Object.fromEntries(new FormData(e.target)))) {
    await loadProfile();
    popup("Success", "Profile saved.");
  }
};
$("#ai-form").onsubmit = async e => {
  e.preventDefault();
  const button = e.target.querySelector("button");
  button.disabled = true;
  $("#answer").textContent = "Thinking...";
  const out = await api("/api/ai", "POST", Object.fromEntries(new FormData(e.target)));
  $("#answer").textContent = out ? out.answer : "";
  button.disabled = false;
};

function submit(form, url, after) {
  $(form).addEventListener("submit", async e => {
    e.preventDefault();
    const f = e.target;
    if (await api(url, "POST", Object.fromEntries(new FormData(f)))) {
      f.reset();
      await load();
      after?.();
    }
  });
}
let editing = null;
const taskButton = $("#task-form button");
$("#task-form").onsubmit = async e => {
  e.preventDefault();
  const url = editing ? "/api/tasks/" + encodeURIComponent(editing) : "/api/tasks";
  if (await api(url, editing ? "PUT" : "POST", Object.fromEntries(new FormData(e.target)))) {
    editing = null;
    taskButton.textContent = "+ Add Task";
    e.target.reset();
    await load();
  }
};
window.addEventListener("focus", load);  // pick up desktop changes
submit("#deadline-form", "/api/deadlines", () => popup("Success", "Deadline assigned successfully!"));

const actions = {
  refresh: load,
  "show-all": load,
  load: async () => { filter = "All"; await load(); },
  save: async () => { if (await load()) popup("Saved", "All changes are already saved to the database."); },
  edit: () => {
    const task = tasks.find(t => t.id === selected);
    if (!task) return popup("No Selection", "Please select a task first.");
    editing = task.id;
    const f = $("#task-form");
    for (const key of ["task_name", "subject", "priority"]) f.elements[key].value = task[key];
    taskButton.textContent = "Save Changes";
    f.scrollIntoView();
  },
  delete: async () => {
    if (!selected) return popup("No Selection", "Please select a task to delete.");
    if (await api("/api/tasks/" + encodeURIComponent(selected), "DELETE")) selected = null;
    await load();
  },
  alert: async () => {
    if (!await load()) return;
    for (const t of tasks.filter(t => pending(t) && t.days >= 0 && t.days <= 3))
      await popup("Deadline Alert", `${t.task_name} deadline is approaching!`);
  }
};

async function handle(el) {
  const d = el.dataset;
  if (d.page) show(d.page);
  else if (d.action) actions[d.action]();
  else if (d.view) { view = d.view; load(); }
  else if (d.filter) { filter = d.filter; selected = null; load(); }
  else if (d.mark) {
    if (!selected) return popup("Warning", "Select a task");
    const ok = await api("/api/tasks/" + encodeURIComponent(selected), "PATCH", { status: d.mark });
    if (ok) { filter = "All"; await load(); popup("Success", "Status Updated"); }
  }
  else if (d.id) { selected = d.id; render(); }
}

document.addEventListener("click", e => {
  const el = e.target.closest("[data-page],[data-action],[data-view],[data-filter],[data-mark],[data-id]");
  if (el) handle(el);
});
document.addEventListener("keydown", e => {
  if ((e.key === "Enter" || e.key === " ") && e.target.matches("li[data-id],tr[data-id]")) {
    e.preventDefault();
    handle(e.target);
  }
});

function setTheme(name) {
  document.documentElement.dataset.theme = name;
  $("#theme").textContent = name === "light" ? "Switch to Dark Mode" : "Switch to Light Mode";
  try { localStorage.theme = name; } catch {}
}
$("#theme").onclick = () => setTheme(document.documentElement.dataset.theme === "light" ? "dark" : "light");
setTheme(document.documentElement.dataset.theme);
show($("section" + (location.hash || "#dashboard")) ? location.hash.slice(1) || "dashboard" : "dashboard");
