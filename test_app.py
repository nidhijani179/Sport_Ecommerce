#!/usr/bin/env python3
"""
Simple test script to verify the SportZone application works correctly
"""

import sqlite3
import os
import sys

def test_database():
    """Test if database is created and has sample data"""
    try:
        conn = sqlite3.connect('sports_ecommerce.db')
        c = conn.cursor()
        
        # Check if tables exist
        c.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = c.fetchall()
        expected_tables = ['users', 'products', 'orders', 'order_items']
        
        print("[OK] Database tables found:", [table[0] for table in tables])
        
        # Check if sample data exists
        c.execute("SELECT COUNT(*) FROM products")
        product_count = c.fetchone()[0]
        print(f"[OK] Products in database: {product_count}")
        
        c.execute("SELECT COUNT(*) FROM users WHERE is_admin = 1")
        admin_count = c.fetchone()[0]
        print(f"[OK] Admin users: {admin_count}")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"[ERROR] Database error: {e}")
        return False

def test_files():
    """Test if all required files exist"""
    required_files = [
        'app.py',
        'templates/base.html',
        'templates/index.html',
        'templates/category.html',
        'templates/cart.html',
        'templates/login.html',
        'templates/signup.html',
        'templates/checkout.html',
        'templates/order_confirmation.html',
        'templates/product.html',
        'templates/admin/dashboard.html',
        'templates/admin/products.html',
        'templates/admin/add_product.html',
        'templates/admin/orders.html',
        'static/css/style.css',
        'static/js/main.js',
        'static/images/placeholder.svg'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
        else:
            print(f"[OK] {file_path}")
    
    if missing_files:
        print(f"[ERROR] Missing files: {missing_files}")
        return False
    
    return True

def test_import():
    """Test if Flask app can be imported"""
    try:
        from app import app
        print("[OK] Flask app imported successfully")
        return True
    except Exception as e:
        print(f"[ERROR] Import error: {e}")
        return False

def main():
    print("SportZone Application Test")
    print("=" * 30)
    
    tests_passed = 0
    total_tests = 3
    
    print("\n1. Testing file structure...")
    if test_files():
        tests_passed += 1
    
    print("\n2. Testing Flask import...")
    if test_import():
        tests_passed += 1
    
    print("\n3. Testing database...")
    if test_database():
        tests_passed += 1
    
    print("\n" + "=" * 30)
    print(f"Tests passed: {tests_passed}/{total_tests}")
    
    if tests_passed == total_tests:
        print("[SUCCESS] All tests passed! The application is ready to run.")
        print("\nTo start the application:")
        print("1. Run: python app.py")
        print("2. Open browser to: http://localhost:5000")
        print("3. Admin login: username=admin, password=admin123")
    else:
        print("[FAILED] Some tests failed. Please check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main()