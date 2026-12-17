// ===============================
// DATA
// ===============================

let mealPlans = [];

let meals = [];

const days = [
  "Monday",
  "Tuesday",
  "Wednesday",
  "Thursday",
  "Friday",
  "Saturday",
  "Sunday",
];

async function loadMealPlans() {
  const url = window.mealplanUrls.getallmealplanwithschedules;

  const response = await fetch(url);

  const data = await response.json();

  if (!response.ok || !data.success) {
    alert("Failed to load meal plans.");
    return;
  }

  if (!Array.isArray(data.meal_plans) || !Array.isArray(data.meals)) {
    alert("Invalid response from server.");
    return;
  }

  mealPlans = data.meal_plans.map(function (plan) {
    return {
      id: plan.id,
      name: plan.name,
      description: plan.description,
      schedule: convertSchedule(plan.schedule),
    };
  });

  meals = data.meals.map(function (m) {
    return {
      id: m.id,
      name: m.name,
      dietaryType: m.dietary_type,
    };
  });

  console.log(mealPlans);
  console.log(meals);
}

function convertSchedule(scheduleArray) {
  var schedule = {};

  scheduleArray.forEach(function (item) {
    schedule[item.day] = item.meal_id;
  });

  return schedule;
}
// ===============================
// HTML ELEMENTS
// ===============================
const plansTable = document.getElementById("plans_tbody");

const planModal = document.getElementById("plan_modal");

const planId = document.getElementById("plan_id");

const planName = document.getElementById("plan_name");

const planDescription = document.getElementById("plan_description");

const planSchedule = document.getElementById("plan_schedule");

const modalTitle = document.getElementById("modal_title");

const deleteModal = document.getElementById("delete_modal");

const deletePlanId = document.getElementById("delete_plan_id");

const saveButton = document.getElementById("save_plan");

// ===============================
// MODALS
// ===============================

function openModal(modal) {
  modal.classList.add("open");
}

function closeModal(modal) {
  modal.classList.remove("open");
}

// ===============================
// BUILD WEEKLY SCHEDULE
// ===============================

function buildSchedule(container, schedule = {}) {
  container.innerHTML = "";

  days.forEach(function (day) {
    var row = document.createElement("div");

    var mealOptions = '<option value="">Select a meal</option>';

    meals.forEach(function (meal) {
      var selected = "";

      if (schedule[day] === meal.id) {
        selected = "selected";
      }

      mealOptions +=
        '<option value="' +
        meal.id +
        '" ' +
        selected +
        ">" +
        meal.name +
        " (" +
        meal.dietaryType +
        ")" +
        "</option>";
    });

    row.className = "schedule-row";

    row.innerHTML =
      '<span class="day-label">' +
      day +
      "</span>" +
      '<select class="plan-day-select" data-day="' +
      day +
      '">' +
      mealOptions +
      "</select>";

    container.appendChild(row);
  });
}

// ===============================
// READ WEEKLY SCHEDULE
// ===============================

function getSchedule(container) {
  var schedule = {};

  var selects = container.querySelectorAll(".plan-day-select");

  selects.forEach(function (select) {
    if (select.value !== "") {
      schedule[select.dataset.day] = Number(select.value);
    }
  });

  return schedule;
}

// ===============================
// RENDER MEAL PLANS
// ===============================

function renderMealPlans() {
  plansTable.innerHTML = "";

  if (mealPlans.length === 0) {
    plansTable.innerHTML =
      "<tr>" +
      '<td colspan="4" style="text-align:center;padding:30px;">' +
      "No meal plans available." +
      "</td>" +
      "</tr>";

    return;
  }

  mealPlans.forEach(function (plan, index) {
    var row = document.createElement("tr");

    row.innerHTML =
      "<td>" +
      plan.name +
      "</td>" +
      "<td>" +
      plan.description +
      "</td>" +
      "<td>" +
      '<span class="badge badge-blue">' +
      "Weekly" +
      "</span>" +
      "</td>" +
      "<td>" +
      '<div class="row-actions" style="justify-content:flex-end;">' +
      '<button type="button" ' +
      'class="btn btn-ghost edit-plan-button" ' +
      'data-index="' +
      index +
      '">' +
      "Edit" +
      "</button>" +
      '<button type="button" ' +
      'class="btn btn-danger delete-plan-button" ' +
      'data-index="' +
      index +
      '">' +
      "Delete" +
      "</button>" +
      "</div>" +
      "</td>";

    plansTable.appendChild(row);
  });

  addPlanButtonEvents();
}

// ===============================
// TABLE BUTTON EVENTS
// ===============================

function addPlanButtonEvents() {
  var editButtons = document.querySelectorAll(".edit-plan-button");

  var deleteButtons = document.querySelectorAll(".delete-plan-button");

  editButtons.forEach(function (button) {
    button.addEventListener("click", function () {
      var index = Number(button.dataset.index);

      openEditPlan(mealPlans[index].id);
    });
  });

  deleteButtons.forEach(function (button) {
    button.addEventListener("click", function () {
      var index = Number(button.dataset.index);

      openDeletePlan(mealPlans[index].id);
    });
  });
}

// ===============================
// OPEN CREATE MODAL
// ===============================

function openCreatePlan() {
  planId.value = "";

  planName.value = "";

  planDescription.value = "";

  modalTitle.textContent = "Create New Meal Plan";

  saveButton.textContent = "Create Plan";

  buildSchedule(planSchedule);

  openModal(planModal);
}

// ===============================
// CREATE PLAN
// ===============================

async function savePlan() {
  var id = planId.value;

  var name = planName.value.trim();

  var description = planDescription.value.trim();

  var schedule = getSchedule(planSchedule);



   if (!description || !name || Object.keys(schedule).length === 0) {
    alert("Please complete all fields.");
    return;
  }

  var formData = new FormData();

  formData.append("Name", name);

  formData.append("Description", description);



  var index = 0;

  for (var day in schedule) {
    formData.append("day[" + index + "]", day);

    formData.append("meal_id[" + index + "]", schedule[day]);

    index++;
  }

  var url = "";

  if (id) {
    url = window.mealplanUrls.editmealplan.replace("0", id);
  } else {
    url = window.mealplanUrls.addmealplan;
  }

  try {
    const response = await fetch(url, {
      method: "POST",
      body: formData,
    });

    const data = await response.json();

    if (!response.ok || !data.success) {
      throw new Error(data.message || "Could not save meal plan.");
    }

    if (id) {
      var index = mealPlans.findIndex(function (plan) {
        return String(plan.id) === String(id);
      });

      if (index !== -1) {
        mealPlans[index] = {
          id: data.meal_plan.id,

          name: data.meal_plan.name,

          description: data.meal_plan.description,

          schedule: convertSchedule(data.meal_plan.schedule),
        };
      }

      alert("Meal plan updated successfully.");
    } else {
      mealPlans.push({
        id: data.meal_plan.id,

        name: data.meal_plan.name,

        description: data.meal_plan.description,

        schedule: convertSchedule(data.meal_plan.schedule),
      });

      alert("Meal plan created successfully.");
    }

    renderMealPlans();
    closeModal(planModal);
  } catch (error) {
    console.error("Save meal plan error:", error);

    alert(error.message);
  }
}
// ===============================
// OPEN EDIT MODAL
// ===============================
function openEditPlan(id) {
  var plan = mealPlans.find(function (item) {
    return String(item.id) === String(id);
  });

  if (!plan) {
    alert("Plan not found");
    return;
  }

  planId.value = plan.id;

  planName.value = plan.name;

  planDescription.value = plan.description;

  modalTitle.textContent = "Edit Meal Plan";

  saveButton.textContent = "Save Changes";

  buildSchedule(planSchedule, plan.schedule);

  openModal(planModal);
}
// ===============================
// OPEN DELETE MODAL
// ===============================

function openDeletePlan(planId) {
  deletePlanId.value = planId;

  openModal(deleteModal);
}

// ===============================
// DELETE PLAN
// ===============================

async function deletePlan() {
  var planId = deletePlanId.value;

  if (!planId){
    return ;
  }
  if(!mealPlans.some(function (plan) { return String(plan.id) === String(planId); })) {
    closeModal(deleteModal);
    alert("Meal plan not found");
    return;
  }
  try{
    const url = window.mealplanUrls.deletemealplan.replace("0", meal_plan_id = planId);

    const response = await fetch(url, {
      method: "DELETE",
    });

    const data = await response.json();

    if(response.status === 409){
    alert(data.message);
    return;
  }
   if (!response.ok || !data.success) {
      throw new Error(data.message || "Could not delete meal plan.");
    }
    mealPlans = mealPlans.filter(function (plan) {
        return String(plan.id) !== String(planId);
    });
    renderMealPlans();
    closeModal(deleteModal);

  }catch(error){
    console.error("Delete meal plan error:", error);
    alert("Failed to delete meal plan.");
    return;
  }
}

// ===============================
// EVENT LISTENERS
// ===============================
document
  .getElementById("create_plan_btn")
  .addEventListener("click", openCreatePlan);

document
  .getElementById("close_plan_modal")
  .addEventListener("click", function () {
    closeModal(planModal);
  });

document.getElementById("cancel_plan").addEventListener("click", function () {
  closeModal(planModal);
});

document.getElementById("save_plan").addEventListener("click", savePlan);

document
  .getElementById("cancel_delete_plan")
  .addEventListener("click", function () {
    closeModal(deleteModal);
  });

document
  .getElementById("confirm_delete_plan")
  .addEventListener("click", deletePlan);

planModal.addEventListener("click", function (event) {
  if (event.target === planModal) {
    closeModal(planModal);
  }
});

deleteModal.addEventListener("click", function (event) {
  if (event.target === deleteModal) {
    closeModal(deleteModal);
  }
});

document.addEventListener("keydown", function (event) {
  if (event.key === "Escape") {
    closeModal(planModal);
    closeModal(deleteModal);
  }
});
// ===============================
// START PAGE
// ===============================

async function startPage() {
  await loadMealPlans();
  renderMealPlans();
}

startPage();
