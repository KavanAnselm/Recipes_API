# Recipe Analytics Dashboard with Flask API and Multi-Filter Pagination System

This project is a **full-stack recipe analytics dashboard** that enables users to browse, search, and analyze recipes interactively.

It combines a **Flask-based REST API**, a **SQLite database**, and a **responsive front-end** built with **HTML, CSS, and JavaScript**.

The application supports **multi-parameter search filters**, **real-time pagination**, and **nutritional data visualization** for enhanced user experience.

## Features

* **Dynamic Search Filters:** Filter recipes by title, cuisine, rating, total time, and calories.
* **Pagination System:** Adjustable pagination (15, 25, or 50 results per page) for efficient browsing.
* **API-Driven Backend:** Flask REST API endpoints for recipe retrieval and search.
* **Interactive UI:** JavaScript-powered front-end with drawer-based detailed recipe view.
* **Nutrient Data Visualization:** Parses JSON nutritional data for each recipe.
* **Responsive Design:** Built with HTML5 and CSS3 for clean layout and cross-device usability.

## Tech Stack

**Frontend:** HTML, CSS, JavaScript
**Backend:** Flask (Python)
**Database:** SQLite
**Data Format:** JSON
**Tools Used:** Jupyter Notebook (for JSON preprocessing)


## Project Structure

```
project/
│
├── app.py                # Main Flask application with routes and rendering
├── api.py                # API endpoints for recipe retrieval and search
├── recipes.db            # SQLite database containing recipe data
├── US_recipes_null.json  # Source JSON data used for ingestion
├── JSON_processing.ipynb # Jupyter notebook for cleaning and preprocessing data
│
├── templates/
│   └── index.html        # Main dashboard UI
│
├── static/
│   ├── styles.css        # CSS styling for the dashboard
│   └── script.js         # Client-side interactivity and API integration
│
└── README.md             # Project documentation
```

## Data Pipeline

* **Data Source:** Recipes and nutrition data extracted from `US_recipes_null.json`.
* **Preprocessing:** Cleaned using `JSON_processing.ipynb` (handles null values and formats nutrients).
* **Storage:** Loaded into `recipes.db` SQLite database.
* **API Layer:** Flask exposes endpoints for queries and filters.
* **Frontend Rendering:** JavaScript dynamically fetches and displays paginated data with filters.
