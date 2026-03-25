from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create DB
def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS routines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            routine TEXT
        )
    ''')
    conn.close()

init_db()

# Home page
@app.route('/')
def index():
    return render_template('index.html')

# Add routine
@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    routine = request.form['routine']

    conn = sqlite3.connect('database.db')
    conn.execute("INSERT INTO routines (name, routine) VALUES (?, ?)", (name, routine))
    conn.commit()
    conn.close()

    return redirect('/')

# Admin panel (view all)
@app.route('/admin')
def admin():
    conn = sqlite3.connect('database.db')
    data = conn.execute("SELECT * FROM routines").fetchall()
    conn.close()

    return render_template('admin.html', data=data)

# Delete
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('database.db')
    conn.execute("DELETE FROM routines WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect('/admin')

# Edit page
@app.route('/edit/<int:id>')
def edit(id):
    conn = sqlite3.connect('database.db')
    data = conn.execute("SELECT * FROM routines WHERE id=?", (id,)).fetchone()
    conn.close()

    return render_template('edit.html', data=data)

# Update
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    name = request.form['name']
    routine = request.form['routine']

    conn = sqlite3.connect('database.db')
    conn.execute("UPDATE routines SET name=?, routine=? WHERE id=?", (name, routine, id))
    conn.commit()
    conn.close()

    return redirect('/admin')

if __name__ == '__main__':
    app.run(debug=True)