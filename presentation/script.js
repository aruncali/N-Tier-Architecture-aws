// PRESENTATION TIER - talks only to the Application tier API
const API = "http://localhost:5000/api"; // change to http://<EC2-PUBLIC-IP>:5000/api on AWS

const list = document.getElementById("taskList");
const input = document.getElementById("taskInput");
const errorEl = document.getElementById("error");

async function loadTasks() {
  try {
    const res = await fetch(`${API}/tasks`);
    const tasks = await res.json();
    list.innerHTML = "";
    tasks.forEach(t => {
      const li = document.createElement("li");
      if (t.is_done) li.classList.add("done");
      const span = document.createElement("span");
      span.textContent = t.title;
      span.onclick = () => toggleTask(t.id);
      const del = document.createElement("button");
      del.textContent = "Delete";
      del.onclick = () => deleteTask(t.id);
      li.append(span, del);
      list.appendChild(li);
    });
  } catch (e) {
    errorEl.textContent = "Cannot reach the application server.";
  }
}

async function addTask() {
  errorEl.textContent = "";
  const res = await fetch(`${API}/tasks`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title: input.value }),
  });
  if (!res.ok) {
    errorEl.textContent = (await res.json()).error;
    return;
  }
  input.value = "";
  loadTasks();
}

async function toggleTask(id) { await fetch(`${API}/tasks/${id}`, { method: "PUT" }); loadTasks(); }
async function deleteTask(id) { await fetch(`${API}/tasks/${id}`, { method: "DELETE" }); loadTasks(); }

document.getElementById("addBtn").onclick = addTask;
input.addEventListener("keydown", e => { if (e.key === "Enter") addTask(); });
loadTasks();
