// ============================================================
// meal-plans.js  –  Data and rendering for Meal Plans page
// ============================================================

// ── Data (replace with real fetch / API calls later) ──────────
// This mirrors what was imported from '../data/mealData' in the
// original React version.

var mealPlans = [
    {
        id: 1,
        name: 'Balanced Wellness Plan',
        description: 'A well-rounded mix of proteins, whole grains and vegetables for everyday healthy eating.',
        duration: '7 days'
    },
    {
        id: 2,
        name: 'Vegetarian Delight',
        description: 'Plant-based meals packed with flavour, fibre and all the nutrients you need.',
        duration: '7 days'
    },
    {
        id: 3,
        name: 'High-Protein Power',
        description: 'Built for active lifestyles, with extra protein to support muscle and recovery.',
        duration: '7 days'
    },
    {
        id: 4,
        name: 'Quick & Easy',
        description: 'Simple recipes that take 20 minutes or less, perfect for busy schedules.',
        duration: '7 days'
    },
    {
        id: 5,
        name: 'Keto Starter',
        description: 'Low-carb, high-fat meals designed to ease you into the ketogenic lifestyle.',
        duration: '14 days'
    },
    {
        id: 6,
        name: 'Mediterranean',
        description: 'Fresh, heart-healthy meals inspired by the classic Mediterranean diet.',
        duration: '14 days'
    }
];

// ── Render: Meal Plan Cards ────────────────────────────────────
// This function does 3 things for every plan in the list above:
// 1. Build a card (a <div>) in memory
// 2. Fill it with HTML using that plan's info
// 3. Add the finished card onto the page

function renderMealPlans() {
    // Find the container in the HTML where cards should go
    var grid = document.getElementById('mp-grid');

    // Loop through every plan in the mealPlans array
    mealPlans.forEach(function(plan) {

        // Create a new empty <div> for this plan
        var card = document.createElement('div');
        card.className = 'mp-card';

        // Fill the div with HTML, inserting this plan's data
        // (the "+" joins text together, plan.xxx grabs that plan's info)
        card.innerHTML =
            '<div class="mp-card-body">' +
                '<div class="mp-card-top">' +
                    '<div class="mp-icon-wrap">' +
                        '<i class="fa-regular fa-calendar"></i>' +
                    '</div>' +
                    '<div class="mp-duration">' +
                        '<i class="fa-regular fa-clock"></i>' +
                        '<span>' + plan.duration + '</span>' +
                    '</div>' +
                '</div>' +
                '<h3>' + plan.name + '</h3>' +
                '<p>' + plan.description + '</p>' +
                '<a href="Meal Plan Details.html?id=' + plan.id + '" class="mp-view-btn">View Plan</a>' +
            '</div>';

        // Add the finished card onto the actual page
        grid.appendChild(card);
    });
}

// ── Init ────────────────────────────────────────────────────────
// Defining the function above doesn't run it — calling it here does.

renderMealPlans();