// ===============================
// DUMMY MEAL DATA
// ===============================

const meals = [
  {
    id: "1",
    name: "Grilled Chicken Salad",
    dietaryType: "High-Protein",
    description: "Lean grilled chicken served over mixed green vegetables.",
    imageName: ""
  },
  {
    id: "2",
    name: "Vegetarian Pasta Primavera",
    dietaryType: "Vegetarian",
    description: "Fresh seasonal vegetables tossed with pasta.",
    imageName: ""
  },
  {
    id: "3",
    name: "Salmon Rice Bowl",
    dietaryType: "High-Protein",
    description: "Grilled salmon served over seasoned rice.",
    imageName: ""
  },
  {
    id: "4",
    name: "Avocado Toast",
    dietaryType: "Vegetarian",
    description: "Smashed avocado served on toasted sourdough bread.",
    imageName: ""
  },
  {
    id: "5",
    name: "Vegetable Stir Fry",
    dietaryType: "Vegetarian",
    description: "Fresh vegetables stir-fried with ginger and garlic.",
    imageName: ""
  },
  {
    id: "6",
    name: "Rainbow Buddha Bowl",
    dietaryType: "Balanced",
    description: "A colourful mixture of grains, vegetables and protein.",
    imageName: ""
  },
  {
    id: "7",
    name: "Beef Tacos",
    dietaryType: "High-Protein",
    description: "Seasoned beef served inside soft corn tortillas.",
    imageName: ""
  }
];

let editingMealIndex = null;
let deletingMealIndex = null;


// ===============================
// GET HTML ELEMENTS
// ===============================

const mealsBody =
  document.getElementById("meals-tbody");

const openAddMealButton =
  document.getElementById("open-add-meal");

const mealModal =
  document.getElementById("modal-meal");

const deleteModal =
  document.getElementById("modal-delete-meal");

const mealForm =
  document.getElementById("meal-form");

const mealModalTitle =
  document.getElementById("meal-modal-title");

const mealSubmitButton =
  document.getElementById("meal-submit-button");

const mealIdInput =
  document.getElementById("meal-id");

const mealNameInput =
  document.getElementById("meal-name");

const mealDietInput =
  document.getElementById("meal-dietary-type");

const mealDescriptionInput =
  document.getElementById("meal-description");

const mealImageInput =
  document.getElementById("meal-image");

const mealImageButton =
  document.getElementById("add-image-button");

const mealImageName =
  document.getElementById("meal-image-name");

const deleteMessage =
  document.getElementById("delete-message");

const confirmDeleteButton =
  document.getElementById("confirm-delete-button");


// ===============================
// HELPER FUNCTIONS
// ===============================

function createMealId() {
  if (meals.length === 0) {
    return "1";
  }

  const largestId = meals.reduce((largest, meal) => {
    return Math.max(largest, Number(meal.id));
  }, 0);

  return String(largestId + 1);
}


function getBadgeClass(dietaryType) {
  const badgeClasses = {
    "High-Protein": "badge-blue",
    "Vegetarian": "badge-green",
    "Vegan": "badge-green",
    "Balanced": "badge-orange",
    "Keto": "badge-orange",
    "Low-Carb": "badge-blue"
  };

  return badgeClasses[dietaryType] || "badge-gray";
}


function getSelectedImageName() {
  if (
    mealImageInput.files &&
    mealImageInput.files.length > 0
  ) {
    return mealImageInput.files[0].name;
  }

  return "";
}


// ===============================
// DISPLAY MEALS
// ===============================

function showEmptyMealsMessage() {
  const row = document.createElement("tr");
  const cell = document.createElement("td");

  cell.colSpan = 3;
  cell.textContent = "No meals available.";
  cell.style.textAlign = "center";
  cell.style.padding = "30px";

  row.appendChild(cell);
  mealsBody.replaceChildren(row);
}


function renderMeals() {
  mealsBody.replaceChildren();

  if (meals.length === 0) {
    showEmptyMealsMessage();
    return;
  }

  meals.forEach((meal, index) => {
    const row = document.createElement("tr");

    const nameCell = document.createElement("td");
    const typeCell = document.createElement("td");
    const actionCell = document.createElement("td");

    const badge = document.createElement("span");

    const actions = document.createElement("div");
    const editButton = document.createElement("button");
    const deleteButton = document.createElement("button");


    // Meal name
    nameCell.textContent = meal.name;


    // Dietary badge
    badge.className =
      `badge ${getBadgeClass(meal.dietaryType)}`;

    badge.textContent = meal.dietaryType;

    typeCell.appendChild(badge);


    // Action buttons container
    actions.className = "actions";
    actions.style.justifyContent = "flex-end";


    // Edit button
    editButton.type = "button";
    editButton.className =
      "btn btn-outline-sm edit-meal-button";

    editButton.textContent = "Edit";

    editButton.addEventListener("click", () => {
      openMealModal(index);
    });


    // Delete button
    deleteButton.type = "button";
    deleteButton.className =
      "btn btn-red-outline delete-meal-button";

    deleteButton.textContent = "Delete";

    deleteButton.addEventListener("click", () => {
      openDeleteModal(index);
    });


    actions.appendChild(editButton);
    actions.appendChild(deleteButton);

    actionCell.appendChild(actions);

    row.appendChild(nameCell);
    row.appendChild(typeCell);
    row.appendChild(actionCell);

    mealsBody.appendChild(row);
  });
}


// ===============================
// OPEN ADD OR EDIT MODAL
// ===============================

function openMealModal(index = null) {
  editingMealIndex = index;

  mealForm.reset();

  mealIdInput.value = "";
  mealImageName.textContent = "No image selected";

  if (index !== null) {
    const meal = meals[index];

    if (!meal) {
      alert("Meal not found.");
      return;
    }

    mealIdInput.value = meal.id;
    mealNameInput.value = meal.name;
    mealDietInput.value = meal.dietaryType;
    mealDescriptionInput.value = meal.description;

    mealModalTitle.textContent = "Edit Meal";
    mealSubmitButton.textContent = "Save Changes";

    if (meal.imageName) {
      mealImageName.textContent =
        `Current image: ${meal.imageName}`;
    }
  } else {
    mealModalTitle.textContent = "Add New Meal";
    mealSubmitButton.textContent = "Add Meal";
  }

  mealModal.classList.add("active");
  document.body.classList.add("modal-open");

  mealNameInput.focus();
}


// ===============================
// CLOSE ADD OR EDIT MODAL
// ===============================

function closeMealModal() {
  mealModal.classList.remove("active");
  document.body.classList.remove("modal-open");

  mealForm.reset();

  mealIdInput.value = "";
  mealImageName.textContent = "No image selected";

  editingMealIndex = null;
}


// ===============================
// SAVE ADDED OR EDITED MEAL
// ===============================

function saveMeal(event) {
  event.preventDefault();

  const name =
    mealNameInput.value.trim();

  const dietaryType =
    mealDietInput.value;

  const description =
    mealDescriptionInput.value.trim();

  const selectedImageName =
    getSelectedImageName();


  if (!name || !dietaryType || !description) {
    alert("Please complete all meal fields.");
    return;
  }


  // Add a new meal
  if (editingMealIndex === null) {
    const newMeal = {
      id: createMealId(),
      name: name,
      dietaryType: dietaryType,
      description: description,
      imageName: selectedImageName
    };

    meals.push(newMeal);

    alert("Meal added successfully.");
  }


  // Edit an existing meal
  else {
    const existingMeal =
      meals[editingMealIndex];

    if (!existingMeal) {
      alert("Meal not found.");
      return;
    }

    existingMeal.name = name;
    existingMeal.dietaryType = dietaryType;
    existingMeal.description = description;

    if (selectedImageName) {
      existingMeal.imageName =
        selectedImageName;
    }

    alert("Meal updated successfully.");
  }

  renderMeals();
  closeMealModal();
}


// ===============================
// OPEN DELETE MODAL
// ===============================

function openDeleteModal(index) {
  const meal = meals[index];

  if (!meal) {
    alert("Meal not found.");
    return;
  }

  deletingMealIndex = index;

  deleteMessage.textContent =
    `Are you sure you want to delete "${meal.name}"?`;

  deleteModal.classList.add("active");
  document.body.classList.add("modal-open");
}


// ===============================
// CLOSE DELETE MODAL
// ===============================

function closeDeleteModal() {
  deleteModal.classList.remove("active");
  document.body.classList.remove("modal-open");

  deleteMessage.textContent = "";
  deletingMealIndex = null;
}


// ===============================
// DELETE MEAL
// ===============================

function removeMeal() {
  if (deletingMealIndex === null) {
    return;
  }

  if (!meals[deletingMealIndex]) {
    alert("Meal not found.");
    closeDeleteModal();
    return;
  }

  meals.splice(deletingMealIndex, 1);

  renderMeals();
  closeDeleteModal();

  alert("Meal deleted successfully.");
}


// ===============================
// ADD MEAL BUTTON
// ===============================

openAddMealButton.addEventListener( "click",event => {event.preventDefault(); openMealModal();});


// ===============================
// FORM SUBMISSION
// ===============================

mealForm.addEventListener("submit",saveMeal);


// ===============================
// IMAGE SELECTION
// ===============================

mealImageButton.addEventListener("click",() => { mealImageInput.click();});


mealImageInput.addEventListener("change",() => {const selectedImageName =getSelectedImageName();
    mealImageName.textContent =
    selectedImageName || "No image selected";
  }
);


// ===============================
// CONFIRM DELETE
// ===============================

confirmDeleteButton.addEventListener("click",removeMeal);


// ===============================
// CLOSE BUTTONS
// ===============================

document.addEventListener("click",event => {
    const closeButton =
      event.target.closest(
        ".modal-close, .modal-footer .btn-outline"
      );

    if (!closeButton) {
      return;
    }

    event.preventDefault();

    if (mealModal.classList.contains("active")) {
      closeMealModal();
    }

    if (deleteModal.classList.contains("active")) {
      closeDeleteModal();
    }
  }
);


// ===============================
// CLOSE WHEN OVERLAY IS CLICKED
// ===============================

function closeModalWhenOverlayIsClicked(event) {
  if (event.target.id === "modal-meal") {
    closeMealModal();
  }

  if (event.target.id === "modal-delete-meal") {
    closeDeleteModal();
  }
}


mealModal.addEventListener("click",closeModalWhenOverlayIsClicked);


deleteModal.addEventListener("click",closeModalWhenOverlayIsClicked);


// ===============================
// CLOSE USING ESCAPE KEY
// ===============================

document.addEventListener(
  "keydown",
  event => {
    if (event.key !== "Escape") {
      return;
    }

    closeMealModal();
    closeDeleteModal();
  }
);

renderMeals();