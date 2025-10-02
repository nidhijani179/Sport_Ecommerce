
<img width="1918" height="887" alt="Screenshot 2025-10-02 235822" src="https://github.com/user-attachments/assets/e8664abf-1d4d-4044-9d68-5957a272884f" />
<img width="1894" height="875" alt="Screenshot 2025-10-02 235814" src="https://github.com/user-attachments/assets/992c9c06-4713-4915-bd89-5cecc3f55ad8" />
<img width="1918" height="943" alt="Screenshot 2025-10-02 235924" src="https://github.com/user-attachments/assets/d5d22c7d-aee0-45f7-bb79-f0dde02a6a45" />
<img width="1909" height="966" alt="Screenshot 2025-10-02 235910" src="https://github.com/user-attachments/assets/3665f92b-e122-42cc-ab21-74251529b650" />
<img width="1898" height="881" alt="Screenshot 2025-10-02 235839" src="https://github.com/user-attachments/assets/3616e588-6fc2-46a6-bbeb-5da28865428a" />

# SportZone - Sports E-commerce Website

A complete full-stack sports e-commerce website built with Flask (Python) backend and modern HTML, CSS, Bootstrap, and JavaScript frontend.

## Features

### Frontend Features
- **Modern, Responsive Design**: Clean and aesthetic UI suitable for Gen Z users
- **Animated Scrolling Effects**: Parallax, fade-in, and slide-up animations
- **Sports Categories**: 12+ sports categories including Aquatic, Boxing, Tennis, Football, etc.
- **Product Catalog**: Product cards with images, prices, and descriptions
- **Shopping Cart**: Add to cart, quantity management, and order summary
- **User Authentication**: Login and signup with session handling
- **Checkout Process**: Complete checkout flow with payment integration
- **Admin Panel**: Product and order management interface

### Backend Features
- **Flask Framework**: Lightweight and efficient Python web framework
- **SQLite Database**: Simple database for products, users, and orders
- **Session Management**: Secure user sessions and cart persistence
- **File Upload**: Product image upload functionality
- **Admin Authentication**: Separate admin access with management capabilities
- **Order Processing**: Complete order workflow from cart to confirmation

### Technical Features
- **Responsive Design**: Mobile, tablet, and desktop compatibility
- **Modern CSS**: Custom animations and hover effects
- **Bootstrap 5**: Professional UI components and grid system
- **Font Awesome**: Comprehensive icon library
- **JavaScript**: Interactive features and form validation
- **Security**: Password hashing and input validation

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or Download the Project**
   ```bash
   cd Sport_Ecommerce
   ```

2. **Install Required Dependencies**
   ```bash
   pip install flask
   ```

3. **Run the Application**
   ```bash
   python app.py
   ```

4. **Access the Website**
   - Open your web browser
   - Navigate to `http://localhost:5000`
   - The website will be running locally

### Default Admin Credentials
- **Username**: `admin`
- **Password**: `admin123`

## Project Structure

```
Sport_Ecommerce/
├── app.py                 # Main Flask application
├── sports_ecommerce.db    # SQLite database (auto-created)
├── README.md             # This file
├── templates/            # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Homepage
│   ├── category.html     # Category pages
│   ├── product.html      # Product detail page
│   ├── cart.html         # Shopping cart
│   ├── checkout.html     # Checkout process
│   ├── order_confirmation.html  # Order success page
│   ├── login.html        # User login
│   ├── signup.html       # User registration
│   └── admin/            # Admin templates
│       ├── dashboard.html    # Admin dashboard
│       ├── products.html     # Product management
│       ├── add_product.html  # Add new product
│       └── orders.html       # Order management
├── static/               # Static files
│   ├── css/
│   │   └── style.css     # Main stylesheet
│   ├── js/
│   │   └── main.js       # JavaScript functionality
│   └── images/
│       ├── products/     # Product images
│       └── placeholder.jpg   # Default image
```

## Database Schema

### Users Table
- `id` (Primary Key)
- `username` (Unique)
- `email` (Unique)
- `password` (Hashed)
- `is_admin` (Boolean)

### Products Table
- `id` (Primary Key)
- `name`
- `category`
- `price`
- `description`
- `image`
- `stock`

### Orders Table
- `id` (Primary Key)
- `user_id` (Foreign Key)
- `total`
- `status`
- `created_at`

### Order Items Table
- `id` (Primary Key)
- `order_id` (Foreign Key)
- `product_id` (Foreign Key)
- `quantity`
- `price`

## Usage Guide

### For Customers
1. **Browse Products**: Navigate through different sports categories
2. **View Product Details**: Click on any product for detailed information
3. **Add to Cart**: Select quantity and add items to your cart
4. **Create Account**: Sign up for a new account or login
5. **Checkout**: Complete your purchase with the checkout process
6. **Order Confirmation**: Receive confirmation of your order

### For Administrators
1. **Admin Login**: Use admin credentials to access the admin panel
2. **Dashboard**: View sales statistics and recent activity
3. **Manage Products**: Add, edit, or delete products
4. **Manage Orders**: View and update order status
5. **Upload Images**: Add product images through the admin interface

## Customization

### Adding New Sports Categories
1. Update the category dropdown in `templates/base.html`
2. Add the new category option in `templates/admin/add_product.html`
3. Update the category icons in `templates/index.html`

### Modifying Styles
- Edit `static/css/style.css` for visual customizations
- Modify color variables in the `:root` section
- Adjust animations and hover effects as needed

### Adding Payment Integration
- Integrate with Stripe, PayPal, or other payment processors
- Update the checkout form in `templates/checkout.html`
- Add payment processing logic in `app.py`

## Deployment

### Local Development
The application is ready to run locally with the provided setup instructions.

### Production Deployment
For production deployment, consider:
1. **Database**: Upgrade to PostgreSQL or MySQL
2. **Security**: Use environment variables for secrets
3. **Web Server**: Deploy with Gunicorn and Nginx
4. **SSL**: Enable HTTPS for secure transactions
5. **Cloud Hosting**: Deploy on AWS, Heroku, or similar platforms

## Browser Compatibility
- Chrome (recommended)
- Firefox
- Safari
- Edge
- Mobile browsers

## Performance Features
- Optimized images and assets
- Efficient database queries
- Responsive design for all devices
- Fast loading animations
- Minimal JavaScript for better performance

## Security Features
- Password hashing with SHA-256
- SQL injection prevention
- XSS protection
- CSRF protection (can be enhanced)
- Secure file uploads

## Future Enhancements
- Payment gateway integration (Stripe/PayPal)
- Email notifications
- Product reviews and ratings
- Wishlist functionality
- Advanced search and filtering
- Inventory management
- Multi-language support
- Mobile app development

## Support
For technical support or questions about this project:
- Review the code comments for implementation details
- Check the Flask documentation for framework-specific questions
- Modify the code as needed for your specific requirements

## License
This project is provided as-is for educational and commercial use. Feel free to modify and distribute according to your needs.

---

**SportZone** - Your Ultimate Sports Equipment Destination
