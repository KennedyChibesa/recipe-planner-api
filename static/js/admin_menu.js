// Opens and closes the sidebar on small screens
const hamburger = document.getElementById("hamburger");
const sidebar = document.getElementById("sidebar");

if (hamburger && sidebar) {
  hamburger.addEventListener("click", () => sidebar.classList.toggle("open"));
}
