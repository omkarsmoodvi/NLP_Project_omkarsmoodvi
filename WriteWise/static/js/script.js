const input = document.getElementById("inputText");
const wordCount = document.getElementById("wordCount");
const charCount = document.getElementById("charCount");
const checkBtn = document.getElementById("checkBtn");

function updateCounts() {
  const text = input.value;
  const words = text.trim() ? text.trim().split(/\s+/).length : 0;
  wordCount.textContent = `${words} words`;
  charCount.textContent = `${text.length} characters`;
}
input.addEventListener("input", updateCounts);

document.getElementById("clearBtn").addEventListener("click", () => {
  input.value = "";
  updateCounts();
  document.getElementById("report").classList.add("hidden");
  document.getElementById("status").classList.remove("hidden");
  document.getElementById("status").innerHTML =
    '<div class="empty-icon">Aa</div><h3>Your report will appear here</h3><p>Enter some text and select “Check my writing”.</p>';
  document.getElementById("issueBadge").textContent = "Not checked";
});

function addText(parent, tag, text, className) {
  const el = document.createElement(tag);
  if (className) el.className = className;
  el.textContent = text;
  parent.appendChild(el);
  return el;
}

function renderList(container, items, emptyMessage) {
  container.innerHTML = "";
  if (!items || items.length === 0) {
    addText(container, "div", emptyMessage, "no-issues");
    return;
  }
  items.forEach(issue => {
    const card = document.createElement("div");
    card.className = "suggestion";
    const top = document.createElement("div");
    top.className = "suggestion-top";
    addText(top, "span", issue.type, "kind");
    card.appendChild(top);

    const change = document.createElement("div");
    change.className = "change";
    addText(change, "del", issue.original || "(missing punctuation)");
    addText(change, "span", "  →  ");
    addText(change, "strong", issue.suggestion);
    card.appendChild(change);
    addText(card, "p", issue.explanation, "explanation");
    container.appendChild(card);
  });
}

checkBtn.addEventListener("click", async () => {
  const text = input.value.trim();
  if (!text) {
    alert("Please enter some text first.");
    input.focus();
    return;
  }

  checkBtn.disabled = true;
  checkBtn.querySelector("span").textContent = "Analyzing...";
  document.getElementById("status").classList.add("hidden");
  document.getElementById("report").classList.add("hidden");

  try {
    const response = await fetch("/check", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({text})
    });
    const data = await response.json();
    if (!response.ok || !data.success) throw new Error(data.message || "Analysis failed.");

    document.getElementById("correctedText").textContent = data.corrected_text;
    document.getElementById("issueBadge").textContent = `${data.issue_count} issue(s)`;
    document.getElementById("issueCount").textContent = `${data.issue_count} found`;
    renderList(document.getElementById("suggestions"), data.issues, "No issues detected by the current checks.");

    document.getElementById("statWords").textContent = data.stats.words;
    document.getElementById("statSentences").textContent = data.stats.sentences;
    document.getElementById("statCharacters").textContent = data.stats.characters;

    const pos = document.getElementById("posOutput");
    const dep = document.getElementById("dependencyOutput");
    pos.textContent = data.pos.available
      ? "POS tags: " + data.pos.items.map(x => `${x.word} (${x.tag})`).join(", ")
      : data.pos.message;
    dep.textContent = data.dependencies.available
      ? "Dependencies: " + data.dependencies.items.map(x => `${x.word} — ${x.dependency} → ${x.head}`).join("; ")
      : data.dependencies.message;

    document.getElementById("report").classList.remove("hidden");
  } catch (error) {
    document.getElementById("status").classList.remove("hidden");
    document.getElementById("status").textContent = error.message;
  } finally {
    checkBtn.disabled = false;
    checkBtn.querySelector("span").textContent = "Check my writing";
  }
});

document.getElementById("copyBtn").addEventListener("click", async () => {
  const text = document.getElementById("correctedText").textContent;
  try {
    await navigator.clipboard.writeText(text);
    document.getElementById("copyBtn").textContent = "Copied!";
    setTimeout(() => document.getElementById("copyBtn").textContent = "Copy corrected text", 1500);
  } catch {
    alert("Clipboard access is unavailable in this browser.");
  }
});

updateCounts();
