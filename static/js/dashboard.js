var hamburger = document.getElementById('hamburger');
var sidebar = document.getElementById('sidebar');

if (hamburger && sidebar) {
    hamburger.addEventListener('click', function() {
        sidebar.classList.toggle('open');
    });
}


var dashboardStats = {};

var recentActivity = [];

var mealPlans = [];

async function loadDetails() {
    try{
        const url =  window.dashboardUrls.recent_activity;

        const response = await fetch(url);

        const data = await response.json();

        if(!response.ok){
            alert("failed to load data");
            return;
        }

        if (!Array.isArray(data.mealPlans) || !Array.isArray(data.recentActivity) || !data.success   ){
            alert("Invalid response from the server.");
            return;
        }
        
        mealPlans = data.mealPlans.map(function(item) {
                return {
                    id: String(item.id),
                    name: item.name,
                    duration: item.duration
                };
            });

        recentActivity = data.recentActivity.map(function(subscriber) {
                return {
                    id: String(subscriber.id),
                    userName: subscriber.userName,
                    action: subscriber.action,
                    date: subscriber.date
                };
            });
        
        dashboardStats.totalMeals = data.totalMeals;
        dashboardStats.totalUsers = data.totalUsers;
        dashboardStats.totalPlans =  mealPlans.length;
        dashboardStats.activeSubscriptions = recentActivity.length;
        renderStatCards();
        renderRecentActivity();
        renderMealPlans();
    }catch(error){
        console.error('Error loading recent activity data:', error);
        alert('Something went wrong while loading the data.');
    }
}
function getStatCards() {
    return [
        {
            title: "Total Meals",
            value: dashboardStats.totalMeals,
            icon: "fa-solid fa-utensils",
            colorClass: "icon-emerald"
        },
        {
            title: "Total Plans",
            value: dashboardStats.totalPlans,
            icon: "fa-regular fa-calendar",
            colorClass: "icon-blue"
        },
        {
            title: "Active Subscriptions",
            value: dashboardStats.activeSubscriptions,
            icon: "fa-solid fa-users",
            colorClass: "icon-orange"
        },
        {
            title: "Total Users",
            value: dashboardStats.totalUsers,
            icon: "fa-solid fa-arrow-trend-up",
            colorClass: "icon-purple"
        }
    ];
}

//Stat Cards 

function renderStatCards() {
    var grid = document.getElementById('stats-grid');

    const statCards = getStatCards();

    grid.innerHTML = '';

    statCards.forEach(function(stat) {
        var card = document.createElement('div');
        card.className = 'stat-card';

        card.innerHTML =
            '<div class="stat-card__icon-wrap ' + stat.colorClass + '">' +
                '<i class="' + stat.icon + '"></i>' +
            '</div>' +
            '<p class="stat-card__label">' + stat.title + '</p>' +
            '<p class="stat-card__value">' + stat.value + '</p>';

        grid.appendChild(card);
    });
}


// Recent Activity
function renderRecentActivity() {
    var list = document.getElementById('activity-list');
    
    list.innerHTML = '';
    
    recentActivity.forEach(function(activity) {
        var dateObj = new Date(activity.date);
        var day   = String(dateObj.getDate()).padStart(2, '0');
        var month = String(dateObj.getMonth() + 1).padStart(2, '0');
        var year  = dateObj.getFullYear();
        var formattedDate = day + '/' + month + '/' + year;

        var item = document.createElement('div');
        item.className = 'activity-item';

        item.innerHTML =
            '<div class="activity-item__left">' +
                '<div class="activity-avatar">' +
                    '<i class="fa-solid fa-user"></i>' +
                '</div>' +
                '<div>' +
                    '<p class="activity-item__name">' + activity.userName + '</p>' +
                    '<p class="activity-item__action">' + activity.action + '</p>' +
                '</div>' +
            '</div>' +
            '<span class="activity-item__date">' + formattedDate + '</span>';

        list.appendChild(item);
    });
}

// Render: Meal Plans

function renderMealPlans() {
    var list = document.getElementById('plans-list');
    
    list.innerHTML = '';

    mealPlans.forEach(function(plan) {
        var item = document.createElement('div');
        item.className = 'plan-item';

        item.innerHTML =
            '<div>' +
                '<p class="plan-item__name">' + plan.name + '</p>' +
                '<p class="plan-item__duration">' + plan.duration + '</p>' +
            '</div>' +
            '<div class="plan-icon">' +
                '<i class="fa-regular fa-calendar"></i>' +
            '</div>';

        list.appendChild(item);
    });
}

document.addEventListener('DOMContentLoaded', function() {
    loadDetails();
});