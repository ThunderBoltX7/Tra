from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.secret_key = 'some_secret_key'  # Change this to a random secret key in production

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def init_db():
    conn = sqlite3.connect('tracelt.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS items
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  title TEXT NOT NULL,
                  description TEXT,
                  type TEXT NOT NULL,
                  image TEXT,
                  place TEXT,
                  date TEXT,
                  contact TEXT,
                  price REAL,
                  condition TEXT,
                  status TEXT DEFAULT 'Available',
                  meet_time TEXT,
                  meet_place TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    conn = sqlite3.connect('tracelt.db')
    c = conn.cursor()
    c.execute("SELECT * FROM items")
    items = c.fetchall()
    conn.close()
    return render_template('index.html', items=items)

@app.route('/add', methods=['GET', 'POST'])
def add_item():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        type_ = request.form['type']
        place = request.form.get('place')
        date = request.form.get('date')
        contact = request.form['contact']
        meet_time = request.form.get('meet_time')
        meet_place = request.form.get('meet_place')
        conn = sqlite3.connect('tracelt.db')
        c = conn.cursor()
        c.execute("INSERT INTO items (title, description, type, image, place, date, contact, price, condition, meet_time, meet_place) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                  (title, description, type_, image, place, date, contact, price, condition, meet_time, meet_place))
        conn.commit()
        conn.close()
        flash('Item added successfully!')
        return redirect(url_for('home'))
    return render_template('add.html')

@app.route('/item/<int:id>')
def item_details(id):
    conn = sqlite3.connect('tracelt.db')
    c = conn.cursor()
    c.execute("SELECT * FROM items WHERE id = ?", (id,))
    item = c.fetchone()
    conn.close()
    if item:
        return render_template('details.html', item=item)
    else:
        return "Item not found", 404

@app.route('/search', methods=['GET', 'POST'])
def search():
    query = request.args.get('q', '')
    type_filter = request.args.get('type', '')
    min_price = request.args.get('min_price', '')
    max_price = request.args.get('max_price', '')
    conn = sqlite3.connect('tracelt.db')
    c = conn.cursor()
    sql = "SELECT * FROM items WHERE 1=1"
    params = []
    if query:
        sql += " AND (title LIKE ? OR description LIKE ?)"
        params.extend(['%' + query + '%', '%' + query + '%'])
    if type_filter:
        sql += " AND type = ?"
        params.append(type_filter)
    if min_price:
        sql += " AND price >= ?"
        params.append(float(min_price))
    if max_price:
        sql += " AND price <= ?"
        params.append(float(max_price))
    c.execute(sql, params)
    items = c.fetchall()
    conn.close()
    return render_template('search.html', items=items, query=query, type_filter=type_filter, min_price=min_price, max_price=max_price)

@app.route('/update_status/<int:id>', methods=['POST'])
def update_status(id):
    new_status = request.form['status']
    conn = sqlite3.connect('tracelt.db')
    c = conn.cursor()
    c.execute("UPDATE items SET status = ? WHERE id = ?", (new_status, id))
    conn.commit()
    conn.close()
    flash('Status updated!')
    return redirect(url_for('item_details', id=id))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))