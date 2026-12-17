// Turns text typed by users into safe HTML, so a name like "<script>" is shown, not run.
function escapeHtml(value) {
  const div = document.createElement("div");
  div.textContent = value ?? "";
  return div.innerHTML.replace(/"/g, "&quot;");
}
