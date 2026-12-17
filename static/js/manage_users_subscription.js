var mealPlans = [];
var users = [];

async function loadDetails() {
    try{
        const url =  window.subscriptionUrls.get_all_subscribers_and_mealplans;

    const response = await fetch(url);

    const data = await response.json();

    if(!response.ok){
        alert("failed to load data");
        return;
    }

    if (!Array.isArray(data.subscribers) || !Array.isArray(data.meal_plans) || !data.success   ){
        alert("Invalid response from the server.");
        return;
    }
    
    mealPlans = data.meal_plans.map(function(item) {
            return {
                id: String(item.id),
                name: item.name
            };
        });

    users = data.subscribers.map(function(subscriber) {
            return {
                id: String(subscriber.id),
                name: subscriber.name,
                phone: subscriber.phone || '',
                planId: String(subscriber.planId),
                status: subscriber.status,
                subscriptionDate: subscriber.subscriptionDate
            };
        });

        renderStats(users);
        renderTable(users);
    }catch(error){
        console.error('Error loading subscription data:', error);
        alert('Something went wrong while loading the data.');
    }
}


// get plan name from planId 
// .find() returns the first match, then we grab .name.
// The "|| 'Unknown Plan'" is a fallback if nothing matches.
function getPlanName(planId) {
    var plan = mealPlans.find(function(p) {
        return p.id === planId;
    });
    return plan ? plan.name : 'Unknown Plan';
}

// format a date string into DD/MM/YYYY
function formatDate(dateStr) {
    if (!dateStr) {
        return "Not available";
    }

    var d = new Date(dateStr);

    if (isNaN(d.getTime())) {
        return dateStr;
    }

    var day = String(d.getDate()).padStart(2, "0");
    var month = String(d.getMonth() + 1).padStart(2, "0");
    var year = d.getFullYear();

    return day + "/" + month + "/" + year;
}


// Stats cards
function renderStats(list) {
    document.getElementById('stat-total').textContent    = list.length;
    document.getElementById('stat-active').textContent   = list.filter(function(u) { return u.status === 'Active'; }).length;
    document.getElementById('stat-inactive').textContent = list.filter(function(u) { return u.status === 'Inactive'; }).length;
}

// This rebuilds the table body every time the search changes.
// filteredList is whichever subset of users we want to show.
function renderTable(filteredList) {
    var tbody = document.getElementById('users-tbody');
    var noResults = document.getElementById('users-no-results');

    // Clear previous rows
    tbody.innerHTML = '';

    if (filteredList.length === 0) {
        noResults.style.display = 'block';
        return;
    }

    noResults.style.display = 'none';

    filteredList.forEach(function(user) {
        var isActive = user.status === 'Active';

        var statusButton = '';

        if (isActive) {
            statusButton =
                '<button class="users-btn users-btn-status" ' +
                        'data-id="' + user.id + '" ' +
                        'data-action="deactivate">' +
                    '<i class="fa-solid fa-ban"></i> Deactivate' +
                '</button>';
        } else {
            statusButton =
                '<button class="users-btn users-btn-status" ' +
                        'data-id="' + user.id + '" ' +
                        'data-action="activate">' +
                    '<i class="fa-solid fa-check"></i> Activate' +
                '</button>';
        }

        var row = document.createElement('tr');

        row.innerHTML =
            '<td>' +
                '<p class="users-td-name">' + escapeHtml(user.name) + '</p>' +
                '<p class="users-td-phone">' + escapeHtml(user.phone) + '</p>' +
            '</td>' +
            '<td>' + escapeHtml(getPlanName(user.planId)) + '</td>' +
            '<td>' +
                '<span class="status-badge ' + (isActive ? 'status-active' : 'status-inactive') + '">' +
                    user.status +
                '</span>' +
            '</td>' +
            '<td>' + formatDate(user.subscriptionDate) + '</td>' +
            '<td>' +
                '<div class="users-actions">' +
                    '<button class="users-btn users-btn-view" data-id="' + user.id + '">' +
                        '<i class="fa-regular fa-eye"></i> View' +
                    '</button>' +
                    statusButton +
                '</div>' +
            '</td>';

        tbody.appendChild(row);
    }); 

    // Attach click listeners to the newly created buttons; do this after building the rows because the buttons
    // didn't exist in the DOM before this point
    attachButtonListeners();
}


function attachButtonListeners() {
    var viewBtns = document.querySelectorAll('.users-btn-view');

    viewBtns.forEach(function(btn) {
        btn.addEventListener('click', function() {
            var userId = btn.getAttribute('data-id');

            var user = users.find(function(u) {
                return u.id === userId;
            });

            if (user) {
                openModal(user);
            }
        });
    });

    var statusBtns = document.querySelectorAll('.users-btn-status');

    statusBtns.forEach(function(btn) {
        btn.addEventListener('click', async function() {
            var userId = btn.getAttribute('data-id');
            var action = btn.getAttribute('data-action');

            if (action === 'deactivate') {
                var confirmed = confirm(
                    'Are you sure you want to deactivate this subscription?'
                );

                if (!confirmed) {
                    return;
                }
            }

            await changeSubscriptionStatus(userId, action);
        });
    });
}

async function changeSubscriptionStatus(userId, action) {
    try {
        var url;
        var newStatus;

        if (action === 'activate') {
            url = window.subscriptionUrls.activate_subscription
                .replace('0', userId);

            newStatus = 'Active';
        } else {
            url = window.subscriptionUrls.deactivate_subscription
                .replace('0', userId);

            newStatus = 'Inactive';
        }

        var response = await fetch(url, {
            method: 'POST'
        });

        var data = await response.json();

        if (!response.ok) {
            alert(data.message || 'Failed to update subscription.');
            return;
        }

        var user = users.find(function(u) {
            return u.id === userId;
        });

        if (user) {
            user.status = newStatus;
        }

        var currentSearch =
            document.getElementById('search-input').value;

        renderFiltered(currentSearch);

    } catch (error) {
        console.error('Subscription status error:', error);
        alert('Something went wrong while updating the subscription.');
    }
}

// Search - filters the users array by name or email, then re-renders.
function renderFiltered(query) {
    var q = query.toLowerCase();
    var filtered = users.filter(function(u) {
        return u.name.toLowerCase().includes(q)
    });
    renderStats(filtered);
    renderTable(filtered);
}

document.getElementById('search-input').addEventListener('input', function() {
    renderFiltered(this.value);
});


// Modals

var modalOverlay = document.getElementById('modal-overlay');
var modalBody    = document.getElementById('modal-body');
var modalClose   = document.getElementById('modal-close');

function openModal(user) {
    // Build the modal content using this user's data
    modalBody.innerHTML =
        '<div>' +
            '<p class="modal-field-label">Name</p>' +
            '<p class="modal-field-value">' + escapeHtml(user.name) + '</p>' +
        '</div>' +
        '<div>' +
            '<p class="modal-field-label">Phone</p>' +
            '<p class="modal-field-value">' + escapeHtml(user.phone) + '</p>' +
        '</div>' +
        '<div>' +
            '<p class="modal-field-label">Current Plan</p>' +
            '<p class="modal-field-value">' + escapeHtml(getPlanName(user.planId)) + '</p>' +
        '</div>' +
        '<div>' +
            '<p class="modal-field-label">Status</p>' +
            '<span class="status-badge ' + (user.status === 'Active' ? 'status-active' : 'status-inactive') + '">' +
                user.status +
            '</span>' +
        '</div>' +
        '<div>' +
            '<p class="modal-field-label">Subscription Date</p>' +
            '<p class="modal-field-value">' + formatDate(user.subscriptionDate) + '</p>' +
        '</div>';

    // Show the overlay
    modalOverlay.classList.add('open');
}

// Close when X is clicked
modalClose.addEventListener('click', function() {
    modalOverlay.classList.remove('open');
});

// Close when clicking the dark overlay behind the box
modalOverlay.addEventListener('click', function(event) {
    // event.target is the element that was actually clicked; we only close if they clicked the overlay itself,
    // not something inside the modal box.
    if (event.target === modalOverlay) {
        modalOverlay.classList.remove('open');
    }
});


// Init

loadDetails();
