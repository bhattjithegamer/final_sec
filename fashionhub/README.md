# FashionHub - ECommerce Website

A complete eCommerce website built with Django, featuring a modern responsive design and full shopping cart functionality.

## Features

### Admin Panel
- **Admin Login/Logout System**: Secure authentication using Django's built-in auth
- **Product Management**: Full CRUD operations for products
- **Product Details**: Add SKU, price, description, images, stock quantity
- **Category Management**: Organize products into Women, Men, and Children categories
- **User Management**: View and manage registered users
- **Dashboard**: Comprehensive admin interface for managing the store

### User Features
- **User Authentication**: Registration, login, and logout system
- **Homepage**: Beautiful landing page with category banners
- **Product Browsing**: Browse products by category (Women, Men, Children)
- **Product Details**: Detailed product pages with images, descriptions, and pricing
- **Search & Filter**: Search products and filter by category
- **Shopping Cart**: Add items to cart, update quantities, remove items
- **Checkout**: Complete checkout process with order confirmation
- **Responsive Design**: Mobile, tablet, and desktop optimized

### Technical Features
- **Django Framework**: Built with Django 5.2.4
- **SQLite Database**: Lightweight database for development
- **Static & Media Files**: Proper handling of CSS, JS, and product images
- **Security**: CSRF protection, secure authentication, input validation
- **Modern UI**: Bootstrap 5, Font Awesome icons, custom CSS animations

## Project Structure

```
fashionhub/
├── fashionhub/          # Main Django project
│   ├── settings.py      # Project settings
│   ├── urls.py          # Main URL configuration
│   └── wsgi.py          # WSGI configuration
├── accounts/            # User authentication app
│   ├── models.py        # User models
│   ├── views.py         # Authentication views
│   ├── urls.py          # Auth URL patterns
│   └── admin.py         # Admin configuration
├── products/            # Product management app
│   ├── models.py        # Product and Category models
│   ├── views.py         # Product views
│   ├── urls.py          # Product URL patterns
│   ├── admin.py         # Product admin interface
│   └── management/      # Management commands
│       └── commands/
│           └── populate_products.py
├── cart/                # Shopping cart app
│   ├── models.py        # Cart and CartItem models
│   ├── views.py         # Cart views
│   ├── urls.py          # Cart URL patterns
│   └── admin.py         # Cart admin interface
├── templates/           # HTML templates
│   ├── base.html        # Base template
│   ├── products/        # Product templates
│   ├── accounts/        # Auth templates
│   └── cart/            # Cart templates
├── static/              # Static files
│   ├── css/
│   │   └── style.css    # Custom styles
│   ├── js/
│   │   └── main.js      # Custom JavaScript
│   └── images/          # Static images
├── media/               # User uploaded files
│   └── products/        # Product images
├── manage.py            # Django management script
└── README.md            # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd fashionhub

# Or download and extract the project files
```

### Step 2: Install Dependencies
```bash
# Install required packages
pip install django pillow

# Or if you have a requirements.txt file
pip install -r requirements.txt
```

### Step 3: Database Setup
```bash
# Create database migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate
```

### Step 4: Create Admin User
```bash
# Create a superuser for admin access
python manage.py createsuperuser

# Follow the prompts to create your admin account
# Username: admin
# Email: admin@fashionhub.com
# Password: admin123 (or your preferred password)
```

### Step 5: Populate Demo Data
```bash
# Add 50 demo products to the database
python manage.py populate_products
```

### Step 6: Run the Development Server
```bash
# Start the development server
python manage.py runserver

# The website will be available at http://127.0.0.1:8000/
```

## Default Credentials

### Admin Access
- **URL**: http://127.0.0.1:8000/admin/
- **Username**: admin
- **Password**: admin123 (or the password you set during setup)

### Demo User Account
You can create a regular user account by visiting:
- **Registration**: http://127.0.0.1:8000/accounts/register/
- **Login**: http://127.0.0.1:8000/accounts/login/

## Usage Guide

### For Administrators

1. **Access Admin Panel**
   - Go to http://127.0.0.1:8000/admin/
   - Login with your admin credentials

2. **Manage Products**
   - Click on "Products" to view all products
   - Click "Add Product" to create new products
   - Edit existing products by clicking on them
   - Delete products using the delete action

3. **Product Management Features**
   - Add product images (upload to media/products/)
   - Set SKU, price, description, and stock quantity
   - Assign categories (Women, Men, Children)
   - Activate/deactivate products

4. **User Management**
   - View all registered users
   - Manage user accounts and permissions

### For Customers

1. **Browse Products**
   - Visit the homepage to see featured products
   - Use the navigation menu to browse by category
   - Use the search bar to find specific products

2. **Product Details**
   - Click on any product to view details
   - See product images, descriptions, pricing, and stock status

3. **Shopping Cart**
   - Login to your account to add items to cart
   - View cart contents and update quantities
   - Remove items from cart

4. **Checkout**
   - Proceed to checkout from your cart
   - Fill in shipping and payment information
   - Complete your order

## Key Features Explained

### Product Categories
- **Women**: 17 products including dresses, blouses, jeans, skirts, etc.
- **Men**: 17 products including shirts, jeans, jackets, suits, etc.
- **Children**: 16 products including t-shirts, dresses, jeans, etc.

### Search & Filter
- Search products by name, description, or SKU
- Filter products by category
- Real-time search suggestions

### Shopping Cart
- Add multiple items to cart
- Update quantities
- Remove items
- View cart total and item count

### Responsive Design
- Mobile-first approach
- Optimized for all screen sizes
- Touch-friendly interface

## Customization

### Adding New Products
1. Go to Admin Panel → Products → Add Product
2. Fill in all required fields
3. Upload product image
4. Set category and stock quantity
5. Save the product

### Modifying Styles
- Edit `static/css/style.css` for custom styling
- Modify templates in the `templates/` directory
- Update JavaScript functionality in `static/js/main.js`

### Database Configuration
- Default: SQLite (good for development)
- For production: Configure PostgreSQL or MySQL in settings.py

## Troubleshooting

### Common Issues

1. **Static Files Not Loading**
   - Ensure `python manage.py collectstatic` is run
   - Check STATIC_URL and STATICFILES_DIRS in settings.py

2. **Media Files Not Displaying**
   - Verify MEDIA_URL and MEDIA_ROOT in settings.py
   - Check file permissions on media directory

3. **Database Errors**
   - Run `python manage.py makemigrations`
   - Run `python manage.py migrate`
   - Check database file permissions

4. **Admin Access Issues**
   - Verify superuser was created correctly
   - Check admin URL patterns in urls.py

### Performance Tips
- Use production database (PostgreSQL/MySQL) for large datasets
- Configure caching for better performance
- Optimize images before uploading
- Use CDN for static files in production

## Security Considerations

- Change default admin password
- Use environment variables for sensitive settings
- Enable HTTPS in production
- Regular security updates
- Input validation and sanitization

## Deployment

### Production Checklist
- [ ] Set DEBUG = False in settings.py
- [ ] Configure production database
- [ ] Set up static file serving
- [ ] Configure media file storage
- [ ] Set up HTTPS
- [ ] Configure logging
- [ ] Set up backup system

### Recommended Hosting
- **Heroku**: Easy deployment with PostgreSQL
- **DigitalOcean**: VPS with full control
- **AWS**: Scalable cloud infrastructure
- **PythonAnywhere**: Django-friendly hosting

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For support and questions:
- Create an issue in the repository
- Contact: support@fashionhub.com

## Version History

- **v1.0.0**: Initial release with full eCommerce functionality
- Complete admin panel
- User authentication system
- Product management
- Shopping cart functionality
- Responsive design

---

**FashionHub** - Your Style, Your Way! 🛍️