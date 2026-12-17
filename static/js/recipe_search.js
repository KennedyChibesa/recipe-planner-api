// Filters the recipe cards as the user types
const searchInput = document.getElementById("recipe-search");
const cards = document.querySelectorAll(".recipe-card");
const count = document.getElementById("recipes-count");

searchInput.addEventListener("input", () => {
  const query = searchInput.value.trim().toLowerCase();
  let shown = 0;

  cards.forEach((card) => {
    const name = card.querySelector(".card-title").textContent.toLowerCase();
    const matches = name.includes(query);
    card.style.display = matches ? "" : "none";
    if (matches) shown++;
  });

  count.textContent = `Showing ${shown} recipes`;
});
