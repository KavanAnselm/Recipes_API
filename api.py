from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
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
    total = cursor.execute("SELECT COUNT(*) as total FROM recipes").fetchone()['total']
    conn.close()
    return jsonify({
        "page": page,
        "limit": limit,
        "total": total,
        "data": recipes
    })

@app.route('/api/recipes/search', methods=['GET'])
@app.route('/api/recipes/search', methods=['GET'])
def search_recipes():
    title = request.args.get('title')
    cuisine = request.args.get('cuisine')
    rating = request.args.get('rating')
    total_time = request.args.get('total_time')
    calories = request.args.get('calories')    
    query = "SELECT * FROM recipes WHERE 1=1"
    params = []

    if title:
        query += " AND title LIKE ?"
        params.append(f"%{title}%")

    if cuisine:
        query += " AND cuisine LIKE ?"
        params.append(f"%{cuisine}%")

    if rating:
        if rating.startswith('>='):
            query += " AND CAST(rating AS FLOAT) >= ?"
            params.append(float(rating[2:]))
        elif rating.startswith('<='):
            query += " AND CAST(rating AS FLOAT) <= ?"
            params.append(float(rating[2:]))
        elif rating.startswith('>'):
            query += " AND CAST(rating AS FLOAT) > ?"
            params.append(float(rating[1:]))
        elif rating.startswith('<'):
            query += " AND CAST(rating AS FLOAT) < ?"
            params.append(float(rating[1:]))
        else:
            query += " AND CAST(rating AS FLOAT) = ?"
            params.append(float(rating))

    if total_time:
        query += " AND CAST(total_time AS FLOAT) <= ?"
        params.append(float(total_time))

    if calories:
        import re
        match = re.match(r'(<=|>=|<|>|=)(\d+)', calories)
        if match:
            op, val = match.groups()
            val = int(val)
            query += f" AND CAST(REPLACE(JSON_EXTRACT(nutrients, '$.calories'), ' kcal', '') AS FLOAT) {op} ?"
            params.append(val)

    query += " ORDER BY CAST(rating AS FLOAT) DESC"
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    recipes = [dict(row) for row in rows]
    return jsonify({"count": len(recipes), "data": recipes})

@app.route('/')
def home():
    return jsonify({"message": "Recipes API is running!"})

if __name__ == '__main__':
    app.run(debug=True)

'''
http://127.0.0.1:5000/api/recipes?page=1&limit=5
http://127.0.0.1:5000/api/recipes/search?title=pie
http://127.0.0.1:5000/api/recipes/search?cuisine=Southern
http://127.0.0.1:5000/api/recipes/search?rating=4.5
http://127.0.0.1:5000/api/recipes/search?total_time=60
'''