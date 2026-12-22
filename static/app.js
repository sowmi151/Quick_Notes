// ---------- Theme switching (looks only, notes are never touched) ----------
const themeButtons = document.querySelectorAll("[data-theme]");

function applyTheme(theme) {
  const root = document.documentElement;
  root.classList.remove("girl-theme", "boy-theme");
  root.classList.add(`${theme}-theme`); // CSS swaps colors and pictures
  themeButtons.forEach((button) => {
    button.setAttribute("aria-pressed", button.dataset.theme === theme);
  });
}

themeButtons.forEach((button) => {
  button.addEventListener("click", () => {
    applyTheme(button.dataset.theme);
    try {
      localStorage.setItem("theme", button.dataset.theme);
    } catch {} // storage can be blocked; switching still works
  });
});

applyTheme(document.documentElement.classList.contains("boy-theme") ? "boy" : "girl");

// ---------- Notes ----------
const form = document.getElementById("note-form");
const textArea = document.getElementById("note-text");
const saveButton = document.getElementById("save-button");
const message = document.getElementById("message");
const notesList = document.getElementById("notes-list");
const emptyState = document.getElementById("empty-state");

function showMessage(text, type = "") {
  message.textContent = text;
  message.className = type; // "success" or "error" sets the color
}

// Call the API and turn any failure into a readable Error.
async function request(url, options) {
  let response;
  try {
    response = await fetch(url, options);
  } catch {
    throw new Error("Cannot reach the server. Check that Flask is running.");
  }
  const data = await response.json().catch(() => null);
  if (!response.ok || data === null) {
    throw new Error(data?.error || "Something went wrong. Please try again.");
  }
  return data;
}

function createNoteElement(note) {
  const item = document.createElement("li");
  item.className = `note color-${note.id % 4}`; // a note keeps its color

  const text = document.createElement("p");
  text.textContent = note.text; // textContent stops notes running as HTML

  const time = document.createElement("time");
  time.dateTime = note.created_at;
  time.textContent = new Date(note.created_at).toLocaleString();

  const remove = document.createElement("button");
  remove.type = "button";
  remove.className = "delete";
  remove.textContent = "Delete";
  remove.addEventListener("click", () => deleteNote(note.id, remove));

  item.dataset.id = note.id;
  item.append(text, time, remove);
  return item;
}

async function deleteNote(id, button) {
  if (!window.confirm("Delete this note? This cannot be undone.")) return;
  button.disabled = true;
  try {
    await request(`/notes/${id}`, { method: "DELETE" });
    showMessage("Note deleted.", "success");
    await loadNotes();
  } catch (error) {
    button.disabled = false;
    showMessage(error.message, "error");
  }
}

async function loadNotes() {
  try {
    const notes = await request("/notes");
    notesList.replaceChildren(...notes.map(createNoteElement));
    emptyState.hidden = notes.length > 0;
  } catch (error) {
    showMessage(error.message, "error");
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault(); // stop the page from reloading
  const text = textArea.value.trim();

  if (!text) {
    showMessage("Please write something before saving.", "error");
    textArea.focus();
    return;
  }

  saveButton.disabled = true; // prevents double saves
  textArea.readOnly = true;   // nothing typed during saving gets lost
  showMessage("Saving...");
  try {
    await request("/notes", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });
    textArea.value = "";
    showMessage("Note saved.", "success");
    await loadNotes();
  } catch (error) {
    showMessage(error.message, "error");
  } finally {
    saveButton.disabled = false;
    textArea.readOnly = false;
  }
});

loadNotes();
