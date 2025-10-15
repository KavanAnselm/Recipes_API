from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)
# Path to your SQLite database
DB_PATH = "recipes.db"
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/api/recipes', methods=['GET'])
def get_recipes():
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 10))
    offset = (page - 1) * limit
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM recipes
        ORDER BY CAST(rating AS FLOAT) DESC
        LIMIT ? OFFSET ?;
    """, (limit, offset))
    rows = cursor.fetchall()
    recipes = [dict(row) for row in rows]
    # Total Count
    total = cursor.execute("SELECT COUNT(*) as total FROM recipes").fetchone()['total']
    conn.close()
    return jsonify({
        "page": page,
        "limit": limit,
        "total": total,
        "data": recipes
    })

@app.route('/api/recipes/search', methods=['GET'])
def search_recipes():
    title = request.args.get('title')
    cuisine = request.args.get('cuisine')
    rating = request.args.get('rating')
    total_time = request.args.get('total_time')
    query = "SELECT * FROM recipes WHERE 1=1"
    params = []
    if title:
        query += " AND title LIKE ?"
        params.append(f"%{title}%")
    if cuisine:
        query += " AND cuisine LIKE ?"
        params.append(f"%{cuisine}%")
    if rating:
        query += " AND CAST(rating AS FLOAT) >= ?"
        params.append(float(rating))
    if total_time:
        query += " AND CAST(total_time AS FLOAT) <= ?"
        params.append(float(total_time))
    query += " ORDER BY CAST(rating AS FLOAT) DESC"
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    rows = cursor.fetchall()
    recipes = [dict(row) for row in rows]
    conn.close()
    return jsonify({"count": len(recipes), "data": recipes})

@app.route('/api/health')
def health():
    return jsonify({"status": "OK", "message": "Recipes API running successfully"})

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)