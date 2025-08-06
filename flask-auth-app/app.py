from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from functools import wraps

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Initialize database
def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    ''')
    conn.commit()
    conn.close()

init_db()

# Login required decorator
def login_required(f):
    @wraps(f)
    def wrapped(*args, **kwargs):
        if 'user' not in session:
            flash('Please log in to access this page.', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return wrapped

# Admin required decorator
def admin_required(f):
    @wraps(f)
    def wrapped(*args, **kwargs):
        if not session.get('admin'):
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return wrapped

@app.route('/')
def home():
    return redirect(url_for('login'))

# ----------- USER REGISTER ----------
@app.route('/register', methods=['GET', 'POST'])
def register():
    error = None
    if request.method == 'POST':
        full_name = request.form['full_name']
        username = request.form['username']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if not full_name or not username or not password or not confirm_password:
            error = "All fields are required."
        elif password != confirm_password:
            error = "Passwords do not match."
        else:
            hashed_pw = generate_password_hash(password)
            conn = sqlite3.connect('users.db')
            c = conn.cursor()
            try:
                c.execute('INSERT INTO users (full_name, username, password) VALUES (?, ?, ?)',
                          (full_name, username, hashed_pw))
                conn.commit()
                session['user'] = username
                flash('Account created successfully!', 'success')
                return redirect(url_for('dashboard'))
            except sqlite3.IntegrityError:
                error = "Username already exists. Try login."
            finally:
                conn.close()
    return render_template('register.html', error=error)

# ----------- USER LOGIN ----------
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        c.execute('SELECT password FROM users WHERE username = ?', (username,))
        result = c.fetchone()
        conn.close()
        if result and check_password_hash(result[0], password):
            session['user'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            error = "Invalid username or password"
    return render_template('login.html', error=error)

# ----------- USER DASHBOARD ----------
@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', username=session['user'])

# ----------- LOGOUT ----------
@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

# ----------- DATABASE VIEW ----------
@app.route('/database')
@login_required
def view_database():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('SELECT id, full_name, username FROM users')
    users = c.fetchall()
    conn.close()
    return render_template('database.html', users=users)

# ----------- ADMIN CREDENTIALS ----------
ADMIN_EMAIL = "abc123@gmail.com"
ADMIN_PASSWORD = "1234567890"

# ----------- ADMIN LOGIN ----------
@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    error = None
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        if email == ADMIN_EMAIL and password == ADMIN_PASSWORD:
            session['admin'] = True
            return redirect(url_for('admin_dashboard'))
        else:
            error = "Invalid admin credentials"
    return render_template('admin_login.html', error=error)

# ----------- ADMIN DASHBOARD WITH CRUD ----------
@app.route('/admin-dashboard')
@admin_required
def admin_dashboard():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('SELECT id, full_name, username FROM users')
    users = c.fetchall()
    conn.close()
    return render_template('admin_dashboard.html', users=users)

# ----------- ADMIN DELETE USER ----------
@app.route('/delete-user/<int:user_id>')
@admin_required
def delete_user(user_id):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('DELETE FROM users WHERE id = ?', (user_id,))
    conn.commit()
    conn.close()
    flash('User deleted.', 'info')
    return redirect(url_for('admin_dashboard'))

@app.route('/add-user', methods=['GET', 'POST'])
@admin_required
def add_user():
    error = None
    if request.method == 'POST':
        full_name = request.form['full_name']
        username = request.form['username']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if not full_name or not username or not password or not confirm_password:
            error = "All fields are required."
        elif password != confirm_password:
            error = "Passwords do not match."
        else:
            hashed_pw = generate_password_hash(password)
            conn = sqlite3.connect('users.db')
            c = conn.cursor()
            try:
                c.execute('INSERT INTO users (full_name, username, password) VALUES (?, ?, ?)',
                          (full_name, username, hashed_pw))
                conn.commit()
                flash('User added successfully!', 'success')
                return redirect(url_for('admin_dashboard'))
            except sqlite3.IntegrityError:
                error = "Username already exists."
            finally:
                conn.close()

    return render_template('admin_add_user.html', error=error)

@app.route('/edit-user/<int:user_id>', methods=['GET', 'POST'])
@admin_required
def edit_user(user_id):
    error = None
    conn = sqlite3.connect('users.db')
    c = conn.cursor()

    if request.method == 'POST':
        full_name = request.form['full_name']
        username = request.form['username']

        try:
            c.execute('UPDATE users SET full_name = ?, username = ? WHERE id = ?', (full_name, username, user_id))
            conn.commit()
            flash('User updated successfully!', 'success')
            return redirect(url_for('admin_dashboard'))
        except sqlite3.IntegrityError:
            error = "Username already exists."

    c.execute('SELECT id, full_name, username FROM users WHERE id = ?', (user_id,))
    user = c.fetchone()
    conn.close()
    
    if not user:
        flash('User not found.', 'error')
        return redirect(url_for('admin_dashboard'))

    return render_template('admin_edit_user.html', user=user, error=error)

# ----------- ADMIN LOGOUT ----------
@app.route('/admin-logout')
def admin_logout():
    session.pop('admin', None)
    flash('Admin logged out.', 'info')
    return redirect(url_for('admin_login'))

if __name__ == '__main__':
    app.run(debug=True)
