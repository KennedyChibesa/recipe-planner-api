let recipes = [];

let currentIngredients = [];
let currentSteps = [];
let editingIngredientIndex = null;
let editingStepIndex = null;


async function loadRecipes() {
     const url = window.recipeUrls.getAllRecipes;

    const response = await fetch(url);

    const data = await response.json();

    if (!response.ok) {
        alert("Failed to load recipes.");
        return;
    }

    if (!data.success || !Array.isArray(data.recipes)) {
        alert("Invalid response from server.");
        return;
    }

    recipes = {};

    data.recipes.forEach(recipe => {
        recipes[recipe.meal_id] = {
            meal_id: recipe.meal_id,
            ingredients: recipe.ingredients,
            steps: recipe.steps
        };
    });

}
 
function getSelectedMealId() {
    const mealSelect = document.getElementById("mealSelect");
    const selectedOption =
        mealSelect.options[mealSelect.selectedIndex];

    return Number(selectedOption?.dataset.mealId);
}
function onMealChange() {
    const mealId = getSelectedMealId();

    const editor = document.getElementById("recipeEditor");
    const empty = document.getElementById("emptyState");

    if (!mealId || !recipes[mealId]) {
        editor.style.display = "none";
        empty.style.display = "block";
        return;
    }

    currentIngredients = recipes[mealId].ingredients.map(
        ingredient => ({ ...ingredient })
    );

    currentSteps = recipes[mealId].steps.map(
        step => ({ ...step })
    );

    empty.style.display = "none";
    editor.style.display = "grid";

    renderIngredients();
    renderSteps();
}
function updateCurrentRecipe() {
    const mealId = getSelectedMealId();

    if (!mealId || !recipes[mealId]) {
        return;
    }

    recipes[mealId].ingredients = currentIngredients.map(
        ingredient => ({ ...ingredient })
    );

    recipes[mealId].steps = currentSteps.map(
        step => ({ ...step })
    );
}
function showEmptyListMessage(container, message) {
  const paragraph = document.createElement("p");
  paragraph.className = "empty-list-message";
  paragraph.textContent = message;
  container.replaceChildren(paragraph);
}

function renderIngredients() {
  const list = document.getElementById("ingredientList");
  const template = document.getElementById("ingredientRowTemplate");

  list.replaceChildren();

  if (currentIngredients.length === 0) {
    showEmptyListMessage(list, "No ingredients have been added.");
    return;
  }

  currentIngredients.forEach((ingredient, index) => {
    const fragment = template.content.cloneNode(true);
    const row = fragment.querySelector(".ingredient-row");

    fragment.querySelector(".ingredient-name").textContent = ingredient.name;
    fragment.querySelector(".ingredient-quantity").textContent =`${ingredient.quantity} ${ingredient.unit}`;

    fragment.querySelector(".ingredient-edit-btn").addEventListener("click", () => openIngredientModal(index));

    fragment.querySelector(".ingredient-delete-btn").addEventListener("click", () => removeIngredient(index));

    list.appendChild(row);
  });
}

function renderSteps() {
  const list = document.getElementById("stepList");
  const template = document.getElementById("stepRowTemplate");

  list.replaceChildren();

  if (currentSteps.length === 0) {
    showEmptyListMessage(list, "No cooking steps have been added.");
    return;
  }

  currentSteps.forEach((step, index) => {
    const fragment = template.content.cloneNode(true);
    const block = fragment.querySelector(".step-block");

    fragment.querySelector(".step-number").textContent = `Step ${ step.step_no ?? index + 1}`;
    fragment.querySelector(".step-description").textContent = step.description;

    fragment
      .querySelector(".step-edit-btn")
      .addEventListener("click", () => openStepModal(index));

    fragment
      .querySelector(".step-delete-btn")
      .addEventListener("click", () => removeStep(index));

    list.appendChild(block);
  });
}

function openIngredientModal(index = null) {
  editingIngredientIndex = index;

  const form = document.getElementById("ingredientForm");
  const modal = document.getElementById("ingredientModal");
  const title = document.getElementById("ingredientModalTitle");
  const nameInput = document.getElementById("ingredientName");
  const quantityInput = document.getElementById("ingredientQuantity");
  const unitInput = document.getElementById("ingredientUnit");

  form.reset();

  if (index !== null) {
    const ingredient = currentIngredients[index];

    if (!ingredient) {
        console.error("Ingredient not found at index:", index);
        return;
    }
    title.textContent = "Edit Ingredient";
    nameInput.value = ingredient.name;
    quantityInput.value = ingredient.quantity;
    unitInput.value = ingredient.unit;
  } else {
    title.textContent = "Add Ingredient";
  }

  modal.classList.add("active");
  document.body.classList.add("modal-open");
  nameInput.focus();
}

function closeIngredientModal() {
  document.getElementById("ingredientModal").classList.remove("active");
  document.getElementById("ingredientForm").reset();
  document.body.classList.remove("modal-open");
  editingIngredientIndex = null;
}

async function saveIngredient(event) {
    event.preventDefault();

    const mealSelect = document.getElementById("mealSelect");
    const selectedOption = mealSelect.options[mealSelect.selectedIndex];
    const mealId = Number(selectedOption.dataset.mealId);
    const ingredientName = document.getElementById("ingredientName").value.trim();
    const ingredientQuantity = document.getElementById("ingredientQuantity").value;
    const ingredientUnit = document.getElementById("ingredientUnit").value;

    if (!mealId) {
        alert("Please select a meal first.");
        return;
    }

    if (!ingredientName || !ingredientQuantity || !ingredientUnit) {
        alert("Please complete all ingredient fields.");
        return;
    }

    const formData = new FormData();

    formData.append("Name", ingredientName);
    formData.append("Quantity", ingredientQuantity);
    formData.append("Units", ingredientUnit);

    const isEditing = editingIngredientIndex !== null;

    let url;
    let method;

    if (isEditing) {
        const ingredientId = currentIngredients[editingIngredientIndex].id;

        url = `/admin/ingrediantes/${ingredientId}/editingredient`;
        method = "POST";
    } else {
        url = `/admin/ingrediantes/${mealId}/addingredient`;
        method = "POST";
    }

    try {
        const response = await fetch(url, {
            method: method,
            body: formData
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(
                data.message || "Could not save ingredient."
            );
        }

        if (isEditing) {
            currentIngredients[editingIngredientIndex] =
                data.ingredient;
        } else {
            currentIngredients.push(data.ingredient);
        }

        updateCurrentRecipe();
        renderIngredients();
        closeIngredientModal();

        editingIngredientIndex = null;

    } catch (error) {
        console.error("Save ingredient error:", error);
        alert(error.message);
    }
}
async function removeIngredient(index) {
  const ingredient = currentIngredients[index];
  const ingredientId =  ingredient.id;


  if (!confirm(`Delete ${ingredient.name}?`)) {
    return;
  }

  try {
        const url = `/admin/ingrediantes/${ingredientId}/deleteingredient`;
        const response = await fetch(url, {
            method: "DELETE", 
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(
                data.message || "Could not delete ingredient."
            );
        }
        currentIngredients.splice(index, 1);
        updateCurrentRecipe();
        renderIngredients();

    } catch (error) {
        console.error("delete ingredient error:", error);
        alert(error.message);
    }
}

function openStepModal(index = null) {
  editingStepIndex = index;

  const form = document.getElementById("stepForm");
  const modal = document.getElementById("stepModal");
  const title = document.getElementById("stepModalTitle");
  const descriptionInput = document.getElementById("stepDescription");

  form.reset();

  if (index !== null) {
    title.textContent = `Edit Step ${ currentSteps[index].step_no ?? index + 1}`;
    descriptionInput.value = currentSteps[index].description;
  } else {
    title.textContent = "Add Cooking Step";
  }

  modal.classList.add("active");
  document.body.classList.add("modal-open");
  descriptionInput.focus();
}

function closeStepModal() {
  document.getElementById("stepModal").classList.remove("active");
  document.getElementById("stepForm").reset();
  document.body.classList.remove("modal-open");
  editingStepIndex = null;
}

async function saveStep(event) {
    event.preventDefault();

    const mealSelect = document.getElementById("mealSelect");

    const selectedOption =
        mealSelect.options[mealSelect.selectedIndex];

    const mealId = Number(selectedOption.dataset.mealId);

    const description =
        document.getElementById("stepDescription").value.trim();

    const isEditing = editingStepIndex !== null;

    if (!mealId) {
        alert("Please select a meal first.");
        return;
    }

    if (!description) {
        alert("Please complete the step field.");
        return;
    }

    const formData = new FormData();

    formData.append("Instruction", description);

    let url;
    let method = "POST";

    if (isEditing) {
        const step = currentSteps[editingStepIndex];
        const stepId = step.id;

        formData.append("StepNumber", step.step_no);

        url = `/admin/recipe/${stepId}/editrecipe`;

    } else {
        // one after the highest number, so deleting a step never causes a repeat
        const stepNo = Math.max(0, ...currentSteps.map(step => step.step_no)) + 1;

        formData.append("StepNumber", stepNo);

        url = `/admin/recipe/${mealId}/addrecipe`;
    }

    try {
        const response = await fetch(url, {
            method: method,
            body: formData
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(
                data.message || "Could not save step."
            );
        }

        if (isEditing) {
            currentSteps[editingStepIndex] = data.step;
        } else {
            currentSteps.push(data.step);
        }

        updateCurrentRecipe();
        renderSteps();
        closeStepModal();

        editingStepIndex = null;

    } catch (error) {
        console.error("Save step error:", error);
        alert(error.message);
    }
}
async function removeStep(index) {
    const step = currentSteps[index];
    const stepId = step.id;

  if (!confirm(`Delete Step ${index + 1}?`)) {
    return;
  }
  try {
        const url = `/admin/recipe/${stepId}/deleterecipe`;
        const response = await fetch(url, {
            method: "DELETE", 
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(
                data.message || "Could not delete step."
            );
        }
        currentSteps.splice(index, 1);
        updateCurrentRecipe();
        renderSteps();

    } catch (error) {
        console.error("delete step error:", error);
        alert(error.message);
    }
}
function closeModalWhenOverlayIsClicked(event) {
  if (event.target.id === "ingredientModal") {
    closeIngredientModal();
  }

  if (event.target.id === "stepModal") {
    closeStepModal();
  }
}

document.getElementById("ingredientModal").addEventListener("click", closeModalWhenOverlayIsClicked);
document.getElementById("stepModal").addEventListener("click", closeModalWhenOverlayIsClicked);

document.addEventListener("keydown", event => {
  if (event.key !== "Escape") {
    return;
  }

  closeIngredientModal();
  closeStepModal();
});
document.addEventListener("DOMContentLoaded", async () => {
    await loadRecipes();

    const mealSelect = document.getElementById("mealSelect");

    mealSelect.addEventListener("change", onMealChange);
});