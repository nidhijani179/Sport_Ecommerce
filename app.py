from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3
import hashlib
import os
from werkzeug.utils import secure_filename
from datetime import datetime
import json

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'
app.config['UPLOAD_FOLDER'] = 'static/images/products'

# Database initialization
def init_db():
    conn = sqlite3.connect('sports_ecommerce.db')
    c = conn.cursor()
    
    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  username TEXT UNIQUE NOT NULL,
                  email TEXT UNIQUE NOT NULL,
                  password TEXT NOT NULL,
                  is_admin INTEGER DEFAULT 0)''')
    
    # Products table
    c.execute('''CREATE TABLE IF NOT EXISTS products
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT NOT NULL,
                  category TEXT NOT NULL,
                  price REAL NOT NULL,
                  description TEXT,
                  image TEXT,
                  stock INTEGER DEFAULT 0)''')
    
    # Orders table
    c.execute('''CREATE TABLE IF NOT EXISTS orders
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id INTEGER,
                  total REAL NOT NULL,
                  status TEXT DEFAULT 'pending',
                  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                  FOREIGN KEY (user_id) REFERENCES users (id))''')
    
    # Order items table
    c.execute('''CREATE TABLE IF NOT EXISTS order_items
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  order_id INTEGER,
                  product_id INTEGER,
                  quantity INTEGER,
                  price REAL,
                  FOREIGN KEY (order_id) REFERENCES orders (id),
                  FOREIGN KEY (product_id) REFERENCES products (id))''')
    
    # Create admin user
    admin_password = hashlib.sha256('admin123'.encode()).hexdigest()
    c.execute("INSERT OR IGNORE INTO users (username, email, password, is_admin) VALUES (?, ?, ?, ?)",
              ('admin', 'admin@sports.com', admin_password, 1))
    
    # Sample products with proper images
    sample_products = [
        ('Swimming Goggles', 'aquatic', 29.99, 'Professional swimming goggles with anti-fog coating and UV protection', 'swimming-goggles.jpg', 50),
        ('Boxing Gloves', 'boxing', 79.99, 'Premium leather boxing gloves for training and competition', 'boxing-gloves.jpg', 30),
        ('Taekwondo Uniform', 'taekwondo', 59.99, 'Traditional white taekwondo dobok with belt', 'taekwondo-uniform.jpg', 25),
        ('Badminton Racket', 'badminton', 89.99, 'Carbon fiber badminton racket for professionals', 'badminton-racket.jpg', 40),
        ('Tennis Racket', 'tennis', 149.99, 'Professional tennis racket with comfortable grip', 'tennis-racket.jpg', 35),
        ('Table Tennis Paddle', 'table-tennis', 39.99, 'High-quality ping pong paddle with rubber coating', 'table-tennis-paddle.jpg', 60),
        ('Fencing Sword', 'fencing', 199.99, 'Professional fencing foil with safety guard', 'fencing-sword.jpg', 15),
        ('Cricket Bat', 'cricket', 129.99, 'Willow cricket bat for professionals and amateurs', 'cricket-bat.jpg', 20),
        ('Football', 'football', 24.99, 'Official size football with premium leather', 'football.jpg', 100),
        ('Basketball', 'basketball', 34.99, 'Professional basketball with excellent grip', 'basketball.jpg', 80),
        ('Running Shoes', 'running', 119.99, 'Lightweight running shoes with cushioned sole', 'running-shoes.jpg', 45),
        ('Gym Dumbbells', 'gym', 89.99, 'Adjustable dumbbells set for home workouts', 'dumbbells.jpg', 30)
    ]
    
    for product in sample_products:
        c.execute("INSERT OR IGNORE INTO products (name, category, price, description, image, stock) VALUES (?, ?, ?, ?, ?, ?)", product)
    
    conn.commit()
    conn.close()

# Routes
@app.route('/')
def home():
    conn = sqlite3.connect('sports_ecommerce.db')
    c = conn.cursor()
    c.execute("SELECT * FROM products LIMIT 8")
    featured_products = c.fetchall()
    conn.close()
    return render_template('index.html', products=featured_products)

@app.route('/category/<category_name>')
def category(category_name):
    conn = sqlite3.connect('sports_ecommerce.db')
    c = conn.cursor()
    c.execute("SELECT * FROM products WHERE category = ?", (category_name,))
    products = c.fetchall()
    conn.close()
    return render_template('category.html', products=products, category=category_name)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    conn = sqlite3.connect('sports_ecommerce.db')
    c = conn.cursor()
    c.execute("SELECT * FROM products WHERE id = ?", (product_id,))
    product = c.fetchone()
    conn.close()
    return render_template('product.html', product=product)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = hashlib.sha256(request.form['password'].encode()).hexdigest()
        
        conn = sqlite3.connect('sports_ecommerce.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
        user = c.fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            session['is_admin'] = user[4]
            return redirect(url_for('admin_dashboard') if user[4] else url_for('home'))
        else:
            flash('Invalid credentials')
    
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = hashlib.sha256(request.form['password'].encode()).hexdigest()
        
        conn = sqlite3.connect('sports_ecommerce.db')
        c = conn.cursor()
        try:
            c.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)", (username, email, password))
            conn.commit()
            flash('Account created successfully')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username or email already exists')
        finally:
            conn.close()
    
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    if 'cart' not in session:
        session['cart'] = {}
    
    product_id = request.form['product_id']
    quantity = int(request.form.get('quantity', 1))
    
    if product_id in session['cart']:
        session['cart'][product_id] += quantity
    else:
        session['cart'][product_id] = quantity
    
    session.modified = True
    return redirect(url_for('cart'))

@app.route('/cart')
def cart():
    if 'cart' not in session or not session['cart']:
        return render_template('cart.html', cart_items=[], total=0)
    
    conn = sqlite3.connect('sports_ecommerce.db')
    c = conn.cursor()
    cart_items = []
    total = 0
    
    for product_id, quantity in session['cart'].items():
        c.execute("SELECT * FROM products WHERE id = ?", (product_id,))
        product = c.fetchone()
        if product:
            item_total = product[3] * quantity
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'total': item_total
            })
            total += item_total
    
    conn.close()
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/checkout')
def checkout():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if 'cart' not in session or not session['cart']:
        return redirect(url_for('cart'))
    
    conn = sqlite3.connect('sports_ecommerce.db')
    c = conn.cursor()
    cart_items = []
    total = 0
    
    for product_id, quantity in session['cart'].items():
        c.execute("SELECT * FROM products WHERE id = ?", (product_id,))
        product = c.fetchone()
        if product:
            item_total = product[3] * quantity
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'total': item_total
            })
            total += item_total
    
    conn.close()
    return render_template('checkout.html', cart_items=cart_items, total=total)

@app.route('/place_order', methods=['POST'])
def place_order():
    if 'user_id' not in session or 'cart' not in session:
        return redirect(url_for('home'))
    
    conn = sqlite3.connect('sports_ecommerce.db')
    c = conn.cursor()
    
    # Calculate total
    total = 0
    for product_id, quantity in session['cart'].items():
        c.execute("SELECT price FROM products WHERE id = ?", (product_id,))
        price = c.fetchone()[0]
        total += price * quantity
    
    # Create order
    c.execute("INSERT INTO orders (user_id, total) VALUES (?, ?)", (session['user_id'], total))
    order_id = c.lastrowid
    
    # Add order items
    for product_id, quantity in session['cart'].items():
        c.execute("SELECT price FROM products WHERE id = ?", (product_id,))
        price = c.fetchone()[0]
        c.execute("INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (?, ?, ?, ?)",
                  (order_id, product_id, quantity, price))
    
    conn.commit()
    conn.close()
    
    # Clear cart
    session.pop('cart', None)
    
    return render_template('order_confirmation.html', order_id=order_id)

# Admin routes
@app.route('/admin')
def admin_dashboard():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))
    
    conn = sqlite3.connect('sports_ecommerce.db')
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM products")
    product_count = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM orders")
    order_count = c.fetchone()[0]
    c.execute("SELECT COUNT(*) FROM users WHERE is_admin = 0")
    user_count = c.fetchone()[0]
    conn.close()
    
    return render_template('admin/dashboard.html', 
                         product_count=product_count, 
                         order_count=order_count, 
                         user_count=user_count)

@app.route('/admin/products')
def admin_products():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))
    
    conn = sqlite3.connect('sports_ecommerce.db')
    c = conn.cursor()
    c.execute("SELECT * FROM products")
    products = c.fetchall()
    conn.close()
    
    return render_template('admin/products.html', products=products)

@app.route('/admin/add_product', methods=['GET', 'POST'])
def admin_add_product():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        name = request.form['name']
        category = request.form['category']
        price = float(request.form['price'])
        description = request.form['description']
        stock = int(request.form['stock'])
        
        # Handle file upload
        image = 'placeholder.svg'
        if 'image' in request.files:
            file = request.files['image']
            if file.filename != '':
                filename = secure_filename(file.filename)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                image = filename
        
        conn = sqlite3.connect('sports_ecommerce.db')
        c = conn.cursor()
        c.execute("INSERT INTO products (name, category, price, description, image, stock) VALUES (?, ?, ?, ?, ?, ?)",
                  (name, category, price, description, image, stock))
        conn.commit()
        conn.close()
        
        flash('Product added successfully')
        return redirect(url_for('admin_products'))
    
    return render_template('admin/add_product.html')

@app.route('/admin/orders')
def admin_orders():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))
    
    conn = sqlite3.connect('sports_ecommerce.db')
    c = conn.cursor()
    c.execute("""SELECT o.id, u.username, o.total, o.status, o.created_at 
                 FROM orders o 
                 JOIN users u ON o.user_id = u.id 
                 ORDER BY o.created_at DESC""")
    orders = c.fetchall()
    conn.close()
    
    return render_template('admin/orders.html', orders=orders)

@app.route('/admin/customers')
def admin_customers():
    if 'user_id' not in session or not session.get('is_admin'):
        return redirect(url_for('login'))
    
    conn = sqlite3.connect('sports_ecommerce.db')
    c = conn.cursor()
    c.execute("SELECT id, username, email FROM users WHERE is_admin = 0")
    customers = c.fetchall()
    conn.close()
    
    return render_template('admin/customers.html', customers=customers)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)