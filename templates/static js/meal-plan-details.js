// ============================================================
// meal-plan-details.js  –  Data and rendering for the
// Meal Plan Detail page
// ============================================================
//
// In React, this page got its data two ways:
//   1. useParams()    -> read the "id" from the URL
//   2. mealPlans.find -> look up the matching plan
//


// ── STEP 1: Data (replace with real fetch / API calls later) ──

var mealPlans = [
    {
        id: '1',
        name: 'Balanced Wellness Plan',
        description: 'A well-rounded mix of proteins, whole grains and vegetables for everyday healthy eating.',
        meals: {
            Monday: 'r1',
            Tuesday: 'r2',
            Wednesday: 'r3',
            Thursday: 'r4',
            Friday: 'r5',
            Saturday: 'r6',
            Sunday: 'r7'
        }
    },
    {
        id: '2',
        name: 'Vegetarian Delight',
        description: 'Plant-based meals packed with flavour, fibre and all the nutrients you need.',
        meals: {
            Monday: 'r2',
            Tuesday: 'r3',
            Wednesday: 'r6',
            Thursday: 'r2',
            Friday: 'r6',
            Saturday: 'r3',
            Sunday: 'r2'
        }
    }
];

var recipes = [
    { id: 'r1', name: 'Grilled Chicken & Quinoa Bowl',   dietaryType: 'High Protein', image: 'images/recipe1.jpg' },
    { id: 'r2', name: 'Vegetable Stir Fry',               dietaryType: 'Vegetarian',   image: 'images/recipe2.jpg' },
    { id: 'r3', name: 'Lentil & Spinach Curry',           dietaryType: 'Vegan',        image: 'images/recipe3.jpg' },
    { id: 'r4', name: 'Baked Salmon with Veggies',        dietaryType: 'Pescatarian',  image: 'images/recipe4.jpg' },
    { id: 'r5', name: 'Turkey & Avocado Wrap',            dietaryType: 'High Protein', image: 'images/recipe5.jpg' },
    { id: 'r6', name: 'Mediterranean Chickpea Salad',     dietaryType: 'Vegetarian',   image: 'images/recipe6.jpg' },
    { id: 'r7', name: 'Beef & Broccoli Stir Fry',         dietaryType: 'High Protein', image: 'images/recipe7.jpg' }
];

var daysOfWeek = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];


// ── STEP 2: Read the "id" from the URL ─────────────────────────
// React's useParams() reads from the URL path, like /meal-plans/2
// Plain HTML pages don't have that kind of routing, so instead our
// link looks like: Meal Plan Details.html?id=2
// That ?id=2 part is called a "query string".
//
// URLSearchParams is a built-in browser tool that reads query
// strings for us. window.location.search grabs everything after
// the "?" in the current page's URL.

var queryParams = new URLSearchParams(window.location.search);
var planId = queryParams.get('id');   // e.g. "2"


// ── STEP 3: Find the matching plan ──────────────────────────────
// .find() loops through the mealPlans array and returns the FIRST
// item where the test inside (p.id === planId) is true.
// This is the plain-JS version of mealPlans.find((p) => p.id === id)

var plan = mealPlans.find(function(p) {
    return String(p.id) === planId;
});


// ── STEP 4: Show the right section ──────────────────────────────

var notFoundSection = document.getElementById('mpd-not-found');
var contentSection = document.getElementById('mpd-content');

if (!plan) {
    // No matching plan was found — show the "not found" message
    notFoundSection.style.display = 'block';
} else {
    // Plan found — show the content and fill it in
    contentSection.style.display = 'block';
    renderPlanDetails(plan);
}


// ── STEP 5: Fill in the plan header + weekly schedule ───────────

function renderPlanDetails(plan) {

    // Fill in the plan name and description
    document.getElementById('mpd-plan-name').textContent = plan.name;
    document.getElementById('mpd-plan-description').textContent = plan.description;

    // Build the weekly schedule list
    var scheduleList = document.getElementById('mpd-schedule-list');

    daysOfWeek.forEach(function(day) {

        // plan.meals[day] gives us a recipe id, e.g. "r3"
        var recipeId = plan.meals[day];

        // Find the matching recipe object using that id
        var recipe = recipes.find(function(r) {
            return r.id === recipeId;
        });

        // If for some reason there's no recipe for this day, skip it
        if (!recipe) {
            return;
        }

        var dayCard = document.createElement('div');
        dayCard.className = 'mpd-day-card';

        dayCard.innerHTML =
            '<div>' +
                '<p class="mpd-day-label">' + day + '</p>' +
                '<h3 class="mpd-recipe-name">' + recipe.name + '</h3>' +
                '<span class="mpd-dietary-badge">' + recipe.dietaryType + '</span>' +
            '</div>' +
            '<div>' +
                '<img class="mpd-recipe-image" src="' + recipe.image + '" alt="' + recipe.name + '">' +
            '</div>' +
            '<div>' +
                '<a href="recipe-details.html?id=' + recipe.id + '" class="mpd-view-recipe-btn">View Recipe</a>' +
            '</div>';

        scheduleList.appendChild(dayCard);
    });
}


// ── STEP 6: Button click handlers ───────────────────────────────
// These replace the onClick={handleGenerateShoppingList} and
// onClick={handleSubscribe} functions from the React version.
// Only attach these if the plan was found (otherwise the
// buttons don't exist on the page).

if (plan) {
    var shoppingListBtn = document.getElementById('mpd-shopping-list-btn');
    var subscribeBtn = document.getElementById('mpd-subscribe-btn');

    shoppingListBtn.addEventListener('click', function() {
        // Collect every recipe id used in this plan
        var recipeIds = Object.values(plan.meals);

        
        var idsString = recipeIds.join(',');  
        window.location.href =
            'shopping-list.html?recipeIds=' + idsString + '&planName=' + encodeURIComponent(plan.name);
    });

    subscribeBtn.addEventListener('click', function() {
        window.location.href = 'Subscribe.html?selectedPlan=' + encodeURIComponent(plan.name);
    });
}