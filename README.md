# Meal Planner

A web app for planning weekly meals. Visitors browse recipes, view weekly meal plans and
subscribe to one. Admins manage everything from a dashboard.

Built with Python, Flask and PostgreSQL.

![Home page](docs/screenshots/home.jpg)

| Recipes | Weekly plan |
|---|---|
| ![Recipes](docs/screenshots/recipes.jpg) | ![Weekly plan](docs/screenshots/plan.jpg) |

| Admin dashboard | Recipe editor |
|---|---|
| ![Dashboard](docs/screenshots/dashboard.jpg) | ![Recipe editor](docs/screenshots/manage-recipe.jpg) |

## Features

**For visitors**
- Browse recipes with images, search by name and filter by dietary type
- View a full week's plan, with a meal for each day
- Subscribe to a meal plan

**For admins**
- Dashboard with totals and recent subscriptions
- Add, edit and delete meals, ingredients, cooking steps and weekly plans
- Activate and deactivate subscriptions

## Design decisions worth knowing

- **Safe deletes.** A meal that a plan uses can't be deleted, and neither can a plan that has
  subscribers.
- **A plan must cover the whole week.** A plan with a missing day is refused, and nothing is
  half-saved.
- **Every admin route checks the login**, not just the pages that link to it.
- **Passwords are stored as bcrypt hashes.** Settings such as the database password live in a
  `.env` file that is never committed.
- **Names typed by visitors are escaped** before they appear on admin pages, so a subscriber
  can't run code in an admin's browser.

## Tech stack

- Python, Flask with blueprints, Jinja templates
- PostgreSQL with Flask-SQLAlchemy
- HTML, CSS and plain JavaScript (`fetch`) for the admin pages

## Architecture

The app uses a **layered architecture** with a service layer:

```
Browser → Routes → Services → Models → PostgreSQL
```

| Layer | Folder | Job |
|---|---|---|
| Presentation | `routes/`, `templates/`, `static/` | Handles requests, checks the admin login, returns pages or JSON |
| Business logic | `services/` | Applies the rules, reads and saves data |
| Data | `models/` | SQLAlchemy models that map to the tables |

Routes call services instead of querying the database, so each rule lives in one place.
The one exception is login, which looks up the admin user directly.

Admin routes are kept apart from the public ones, in `routes/AdmineRoutes/`.

How the tables relate:

```
Meal ──< Ingredient
Meal ──< Recipe (cooking steps)
Meal ──< PlanMeal >── Mealplan ──< Subscription
```

## Running it

You need Python 3 and a running PostgreSQL server.

```bash
# 1. Get the code and install the packages
git clone https://github.com/KennedyChibesa/recipe-planner-api.git
cd recipe-planner-api
pip install -r requirements.txt

# 2. Create an empty database
createdb recipe_planner

# 3. Copy the settings file, then fill in your password and a secret key
cp .env.example .env

# 4. Create the tables, your admin user and some sample meals
flask --app app init-db
flask --app app create-admin
flask --app app seed-demo

# 5. Start the app, then open http://127.0.0.1:5000
flask --app app run
```

The admin login is the button at the top right of the page.

## Contributors

- [KennedyChibesa](https://github.com/KennedyChibesa): backend, database and admin pages
- [kabasochisonga](https://github.com/kabasochisonga): frontend, including the first page designs

## Status

This is a student project with demo data. Next steps are automated tests, CSRF protection on
the forms and a live demo.
