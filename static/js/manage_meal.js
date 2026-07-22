// ===============================
// DUMMY MEAL DATA
// ===============================

var meals = [];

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

async function loadData() {
  try{
  const url = window.mealUrls.getallmeals;

  const response = await fetch (url);

  const data = await response.json();

  if (!response.ok || !data.success){
    alert("failed to load meal data from server.");
    return;
  }
  if (!Array.isArray(data.meals) ) {
        alert("Invalid response from server.");
        return;
    }

    meals = data.meals.map(function(m){
      return{
        id: m.id,
        name: m.name,
        dietaryType: m.dietary_type,
        imageUrl: m.image_url
      }
    })
    renderMeals();
    console.log(meals);
  }catch(error){
        console.error('Error loading meal data:', error);
        alert('Something went wrong while loading the data.');
    }
}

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
    "HighProtein": "badge-blue",
    "Vegetarian": "badge-green",
    "Balanced": "badge-orange",
  };

  return badgeClasses[dietaryType] || "badge-gray";
}


function getSelectedImage() {
  if (mealImageInput.files && mealImageInput.files.length > 0) {
    return mealImageInput.files[0];
  }

  return null;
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
  mealsBody.innerHTML = "";

  if (meals.length === 0) {
    mealsBody.innerHTML =
      '<tr>' +
        '<td colspan="3" style="text-align:center;padding:30px;">' +
          'No meals available.' +
        '</td>' +
      '</tr>';

    return;
  }

  meals.forEach(function(meal, index) {
    var row = document.createElement("tr");

    row.innerHTML =
      '<td>' +
        meal.name +
      '</td>' +

      '<td>' +
        '<span class="badge ' +
          getBadgeClass(meal.dietaryType) +
        '">' +
          meal.dietaryType +
        '</span>' +
      '</td>' +

      '<td>' +
        '<div class="actions" style="justify-content:flex-end;">' +

          '<button type="button" ' +
            'class="btn btn-outline-sm edit-meal-button" ' +
            'data-index="' + index + '">' +
            'Edit' +
          '</button>' +

          '<button type="button" ' +
            'class="btn btn-red-outline delete-meal-button" ' +
            'data-index="' + index + '">' +
            'Delete' +
          '</button>' +

        '</div>' +
      '</td>';

    mealsBody.appendChild(row);
  });
}
mealsBody.addEventListener("click", function(event) {
  var editButton = event.target.closest(".edit-meal-button");

  var deleteButton = event.target.closest(".delete-meal-button");

  if (editButton) {
    var mealIndex = Number(editButton.dataset.index);
    openMealModal(mealIndex);
  }

  if (deleteButton) {
    var mealIndex = Number(deleteButton.dataset.index);
    openDeleteModal(mealIndex);
  }
});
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

    mealModalTitle.textContent = "Edit Meal";
    mealSubmitButton.textContent = "Save Changes";

    if (meal.imageUrl) {
      mealImageName.textContent =
        `Current image: ${meal.imageUrl}`;
    }
  } else {
    mealModalTitle.textContent = "Add New Meal";
    mealSubmitButton.textContent = "Add Meal";
  }

  mealModal.classList.add("active");
  document.body.classList.add("modal-open");

  mealNameInput.focus();
}
function closeMealModal() {
  mealModal.classList.remove("active");
  document.body.classList.remove("modal-open");

  mealForm.reset();

  mealIdInput.value = "";
  mealImageName.textContent = "No image selected";

  editingMealIndex = null;
}
async function saveMeal(event) {
  event.preventDefault();

  const name = mealNameInput.value.trim();
  const dietaryType = mealDietInput.value;
  const selectedImage = getSelectedImage();

  if (!name || !dietaryType) {
    alert("Please complete all fields.");
    return;
  }

  const isEditing = editingMealIndex !== null;

  // Require an image only when creating a new meal
  if (!isEditing && !selectedImage) {
    alert("Please select an image.");
    return;
  }

  const formData = new FormData();

  console.log(dietaryType);

  formData.append("MealName", name);
  formData.append("DietaryType", dietaryType);

  if (selectedImage) {
    formData.append("image", selectedImage);
  }

  let url = "";

  if (isEditing) {
    const meal = meals[editingMealIndex];

    if (!meal) {
      alert("Meal not found.");
      return;
    }

    url = window.mealUrls.editmeal.replace("0", meal.id );
  } else {
    url = window.mealUrls.addmeal;
  }

  try {
    const response = await fetch(url, {
      method: "POST",
      body: formData
    });

    const data = await response.json();

    if (!response.ok || !data.success) {
      throw new Error(
        data.message || "Could not save meal."
      );
    }

    if (isEditing) {
      meals[editingMealIndex] = {
        id: data.meal.id,
        name: data.meal.name,
        dietaryType: data.meal.dietary_type,
        imageUrl: data.meal.image_url
      };

      alert("Meal updated successfully.");
    } else {
      meals.push({
        id: data.meal.id,
        name: data.meal.name,
        dietaryType: data.meal.dietary_type,
        imageUrl: data.meal.image_url
      });

      alert("Meal added successfully.");
    }

    renderMeals();
    closeMealModal();

    editingMealIndex = null;

  } catch (error) {
    console.error("Save meal error:", error);
    alert(error.message);
  }
}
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
function closeDeleteModal() {
  deleteModal.classList.remove("active");
  document.body.classList.remove("modal-open");

  deleteMessage.textContent = "";
  deletingMealIndex = null;
}

async function removeMeal() {
  if (deletingMealIndex === null) {
    return;
  }

  if (!meals[deletingMealIndex]) {
    alert("Meal not found.");
    closeDeleteModal();
    return;
  }
  try {
          const mealId = meals[deletingMealIndex].id;

          const url = window.mealUrls.deletemeal.replace("0", mealId);;
          const response = await fetch(url, {
              method: "DELETE", 
          });

          const data = await response.json();

          if (!response.ok || !data.success) {
              throw new Error(
                  data.message || "Could not delete meal."
              );
          }
          meals.splice(deletingMealIndex, 1);
          
            renderMeals();
            closeDeleteModal();

      } catch (error) {
          console.error("delete ingredient error:", error);
          alert(error.message);
      }
 }
openAddMealButton.addEventListener( "click",event => {event.preventDefault(); openMealModal();});
mealForm.addEventListener("submit",saveMeal);
mealImageButton.addEventListener("click",() => { mealImageInput.click();});
mealImageInput.addEventListener(
  "change",
  function () {
    const selectedImage = getSelectedImage();

    mealImageName.textContent =
      selectedImage
        ? selectedImage.name
        : "No image selected";
  }
);
confirmDeleteButton.addEventListener("click",removeMeal);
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

loadData();