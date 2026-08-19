# Recipe API

[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)](https://www.sqlite.org/)
[![HTML5](https://img.shields.io/badge/Frontend-HTML5-orange)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/Styling-CSS3-blue)](https://developer.mozilla.org/en-US/docs/Web/CSS)
[![JavaScript](https://img.shields.io/badge/Frontend-JavaScript-yellow)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)

**Recipe API** is a full-stack Flask-based recipe analytics dashboard for browsing, searching, filtering, and inspecting recipe data. The application combines a Flask REST API, a SQLite database, and a browser-based frontend built with HTML, CSS, and JavaScript.

The dashboard provides paginated recipe browsing, title and cuisine search, rating-based ordering, detailed recipe information, and nutritional-data visualization.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Architecture Diagram](#architecture-diagram)
- [Project Flow Diagram](#project-flow-diagram)
- [Key Components](#key-components)
- [Data Pipeline](#data-pipeline)
- [API Endpoints](#api-endpoints)
- [Setup & Installation](#setup--installation)
- [Running the Application](#running-the-application)
- [Using the Dashboard](#using-the-dashboard)
- [API Examples](#api-examples)
- [Troubleshooting](#troubleshooting)
- [Future Improvements](#future-improvements)

---

## Overview

The Recipe API project provides a simple full-stack interface over a SQLite recipe database.

The application supports:

- Recipe retrieval through a Flask REST API
- Pagination for efficient recipe browsing
- Search by recipe title
- Search by cuisine
- Rating-based filtering and ordering
- Total-time filtering
- Nutrition filtering in the standalone API implementation
- Interactive recipe details through a slide-out drawer
- Nutritional information rendered from JSON data
- Responsive browser-based presentation
- JSON preprocessing through a Jupyter notebook

The main dashboard is served by `app.py`, while `api.py` contains a standalone API-oriented implementation with additional search handling.

---

## Features

### Dynamic Recipe Search

Recipes can be searched using parameters such as:

- Title
- Cuisine
- Rating
- Total cooking time
- Calories in the standalone API implementation

### Pagination

The dashboard supports:

- 15 results per page
- 25 results per page
- 50 results per page

The backend uses SQL `LIMIT` and `OFFSET` to retrieve the appropriate page of results.

### Recipe Details Drawer

Clicking a recipe row opens a slide-out details panel containing:

- Recipe title
- Cuisine
- Description
- Total time
- Preparation time
- Cooking time
- Nutritional information

### Rating Visualization

Recipe ratings are converted into a five-star visual representation in the frontend.

### Nutrition Visualization

Nutritional information stored as JSON in the database is parsed by JavaScript and displayed dynamically in a nutrition table.

### REST API

The Flask backend exposes endpoints for:

- Paginated recipe retrieval
- Recipe searching
- API health checking

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python |
| Web Framework | Flask |
| Database | SQLite |
| Frontend | HTML5 |
| Styling | CSS3 |
| Client-side Logic | JavaScript |
| Data Format | JSON |
| Data Processing | Jupyter Notebook |
| Database Access | Python `sqlite3` |

---

## Project Structure

```text
Recipes_API/
│
├── app.py                    # Main Flask application and dashboard routes
├── api.py                    # Standalone Flask API implementation
├── recipes.db                # SQLite database containing recipe data
├── US_recipes_null.json      # Source recipe dataset
├── JSON_processing.ipynb     # Data cleaning and preprocessing notebook
│
├── templates/
│   └── index.html            # Recipe dashboard HTML
│
├── static/
│   ├── styles.css            # Dashboard styling
│   └── script.js             # Frontend logic and API integration
│
└── README.md                 # Project documentation
```

---

## Architecture Diagram

```text
+-----------------------------+
|        Recipe Dataset       |
|     US_recipes_null.json    |
+--------------+--------------+
               |
               v
+-----------------------------+
|      Data Preprocessing     |
|   JSON_processing.ipynb     |
+--------------+--------------+
               |
               v
+-----------------------------+
|        SQLite Database      |
|         recipes.db          |
+--------------+--------------+
               |
               v
+-----------------------------+
|       Flask Backend         |
|          app.py             |
|                             |
|  /api/recipes               |
|  /api/recipes/search        |
|  /api/health                |
+--------------+--------------+
               |
               v
+-----------------------------+
|      JavaScript Frontend    |
|         script.js           |
+--------------+--------------+
               |
               v
+-----------------------------+
|       Recipe Dashboard      |
|        index.html           |
|        styles.css           |
+-----------------------------+
```

---

## Project Flow Diagram

```text
Recipe JSON Dataset
        │
        ▼
Data Cleaning & Preprocessing
        │
        ▼
SQLite Database
        │
        ▼
Flask REST API
        │
        ├──────────────► Recipe Retrieval
        │
        ├──────────────► Search & Filtering
        │
        └──────────────► Health Check
        │
        ▼
JavaScript API Requests
        │
        ▼
Paginated Recipe Table
        │
        ▼
Recipe Details Drawer
        │
        ▼
Nutrition Information
```

---

## Key Components

### `app.py`

The primary Flask application.

Responsibilities include:

- Creating the Flask application
- Connecting to `recipes.db`
- Serving the dashboard
- Providing recipe retrieval
- Providing recipe search
- Providing an API health endpoint

The main routes are:

```text
GET /
GET /api/recipes
GET /api/recipes/search
GET /api/health
```

### `api.py`

`api.py` contains a separate API-focused Flask implementation.

Compared with the dashboard backend, this version additionally handles:

- More flexible rating operators such as `>=`, `<=`, `>`, `<`, and `=`
- Calories filtering using the JSON stored in the `nutrients` column
- Direct API usage without rendering the dashboard

### `templates/index.html`

Defines the dashboard interface.

The page contains:

- Title and cuisine search fields
- Search button
- Results-per-page selector
- Recipe table
- Pagination container
- Recipe details drawer

### `static/script.js`

Handles client-side behavior.

Responsibilities include:

- Fetching recipe data from the Flask API
- Building search URLs
- Rendering recipe rows
- Rendering star ratings
- Generating pagination controls
- Opening and closing the recipe details drawer
- Parsing nutritional JSON

### `static/styles.css`

Contains the dashboard styling, including:

- Layout
- Search controls
- Tables
- Pagination buttons
- Recipe details drawer
- Responsive presentation elements

### `recipes.db`

SQLite database containing the processed recipe records consumed by the Flask API.

### `US_recipes_null.json`

Source JSON dataset used as the input for data preparation.

### `JSON_processing.ipynb`

Jupyter notebook used for preprocessing the source recipe data before storage in SQLite.

---

## Data Pipeline

The project follows a straightforward data-processing pipeline:

### 1. Source Data

Recipe information originates from:

```text
US_recipes_null.json
```

### 2. Preprocessing

The source data is processed using:

```text
JSON_processing.ipynb
```

The preprocessing stage prepares the recipe data for database storage and handles the source JSON structure.

### 3. Database Storage

Processed recipe records are stored in:

```text
recipes.db
```

The Flask application connects to the SQLite database using Python's built-in `sqlite3` module.

### 4. API Layer

Flask queries the database and returns recipe information as JSON.

### 5. Frontend

The JavaScript client requests data from the API and dynamically renders:

- Recipe rows
- Ratings
- Pagination
- Detailed recipe information
- Nutritional information

---

## API Endpoints

### `GET /`

Returns the recipe dashboard when using `app.py`.

```text
http://127.0.0.1:5000/
```

---

### `GET /api/health`

Returns a simple health status.

Example response:

```json
{
  "status": "OK",
  "message": "Recipes API running successfully"
}
```

---

### `GET /api/recipes`

Returns a paginated list of recipes ordered by rating.

#### Query Parameters

| Parameter | Default | Description |
|---|---:|---|
| `page` | `1` | Page number |
| `limit` | `10` | Number of records returned |

#### Example

```text
/api/recipes?page=1&limit=10
```

#### Response Structure

```json
{
  "page": 1,
  "limit": 10,
  "total": 100,
  "data": []
}
```

The actual `total` value depends on the records stored in `recipes.db`.

---

### `GET /api/recipes/search`

Searches recipes using optional parameters.

Supported parameters in the main dashboard implementation include:

| Parameter | Description |
|---|---|
| `title` | Partial title match |
| `cuisine` | Partial cuisine match |
| `rating` | Minimum rating |
| `total_time` | Maximum total time |

The standalone `api.py` implementation additionally supports:

| Parameter | Description |
|---|---|
| `calories` | Nutrition-based calorie comparison |

#### Example

```text
/api/recipes/search?title=pie
```

```text
/api/recipes/search?cuisine=Southern
```

```text
/api/recipes/search?rating=4.5
```

```text
/api/recipes/search?total_time=60
```

---

## API Examples

### Retrieve the first five recipes

```bash
curl "http://127.0.0.1:5000/api/recipes?page=1&limit=5"
```

### Search by title

```bash
curl "http://127.0.0.1:5000/api/recipes/search?title=pie"
```

### Search by cuisine

```bash
curl "http://127.0.0.1:5000/api/recipes/search?cuisine=Southern"
```

### Filter by rating

```bash
curl "http://127.0.0.1:5000/api/recipes/search?rating=4.5"
```

### Filter by total time

```bash
curl "http://127.0.0.1:5000/api/recipes/search?total_time=60"
```

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/KavanAnselm/Recipes_API.git
cd Recipes_API
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

#### Windows

```bash
venv\Scripts\activate
```

#### Linux/macOS

```bash
source venv/bin/activate
```

### 3. Install Flask

The repository currently does not include a `requirements.txt` file, so Flask can be installed directly:

```bash
pip install Flask
```

### 4. Verify the database

Make sure the following file exists in the project root:

```text
recipes.db
```

The repository already contains the SQLite database.

---

## Running the Application

Start the main Flask application:

```bash
python app.py
```

The Flask development server should start on:

```text
http://127.0.0.1:5000/
```

Open the URL in a browser to access the Recipe Dashboard.

---

## Using the Dashboard

### 1. Browse Recipes

When the dashboard loads, it requests recipe data from:

```text
/api/recipes
```

Recipes are displayed in a table containing:

- Title
- Cuisine
- Rating
- Total Time
- Serves

### 2. Search Recipes

Enter a title or cuisine and select **Search**.

The frontend dynamically constructs a request to:

```text
/api/recipes/search
```

### 3. Change Page Size

The dashboard supports:

```text
15 per page
25 per page
50 per page
```

### 4. Open Recipe Details

Click a recipe row to open the details drawer.

The drawer displays recipe metadata and nutritional information parsed from the recipe's JSON nutrient data.

---

## Troubleshooting

### Flask command not found

Make sure the virtual environment is activated and Flask is installed:

```bash
pip install Flask
```

### Database not found

Ensure that:

```text
recipes.db
```

exists in the same directory from which the Flask application is executed.

### Dashboard does not load

Confirm that the Flask server is running:

```bash
python app.py
```

Then visit:

```text
http://127.0.0.1:5000/
```

### API returns no recipes

Check that `recipes.db` contains the expected `recipes` table and records.

### Nutritional information is missing

The frontend expects the `nutrients` database field to contain JSON data. Invalid or empty JSON will result in an empty nutrition table.

---

## Future Improvements

Potential improvements for the project include:

- Add a `requirements.txt` file for reproducible installation
- Consolidate `app.py` and `api.py` into a single Flask application
- Add pagination to search results
- Add frontend filters for rating, total time, and calories
- Add API documentation using Swagger/OpenAPI
- Add automated tests for API endpoints
- Add input validation and error handling
- Add database indexing for frequently queried fields
- Add environment-based configuration
- Add production deployment configuration
- Add richer nutrition charts and analytics
- Add recipe sorting options beyond rating

---

## License

No explicit license is currently specified in the repository.

If this project is intended for public distribution, add an appropriate license file such as `MIT`, `Apache-2.0`, or another license that matches the project's intended usage.
