let lastSavedText = "";

async function saveText() {
  const text = document.getElementById("scratch").value;

  // don't save empty text
  if (text.trim() === "") return;

  // don't save if it has no change
  if (text === lastSavedText) {
    console.log("skip save (no change)");
    return;
  }

  await fetch("/save", {
    method: "POST",
    body: text
  });

  // log text if saved it successfully
  lastSavedText = text;

  await loadSavedFile();
}

async function loadSavedFile() {
  try {
    const response = await fetch("scratch_file.txt");
    if (!response.ok) return;

    const text = await response.text();
    document.getElementById("saved").value = text;
  } catch (e) {
    console.log("scratch_file.txt not found yet");
  }
}

// Save with "Ctrl+s"
document.addEventListener("keydown", async function(event) {
  if (event.ctrlKey && event.key === "s") {
    event.preventDefault();
    await saveText();
  }
});

// automatic save at every 30 seconds
setInterval(saveText, 30 * 1000);

window.onload = loadSavedFile;
