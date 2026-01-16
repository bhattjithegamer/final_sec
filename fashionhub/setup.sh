#!/bin/bash

# FashionHub Setup Script
# This script will set up the FashionHub eCommerce website

echo "🚀 Setting up FashionHub eCommerce Website..."
echo "=============================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Install dependencies
echo "📦 Installing dependencies..."
pip install --break-system-packages django pillow

# Set PATH for Django admin
export PATH=$PATH:/home/ubuntu/.local/bin

# Create database migrations
echo "🗄️ Creating database migrations..."
python3 manage.py makemigrations

# Apply migrations
echo "🗄️ Applying database migrations..."
python3 manage.py migrate

# Create admin user
echo "👤 Creating admin user..."
python3 manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(username='admin').exists():
    user = User.objects.create_superuser('admin', 'admin@fashionhub.com', 'admin123')
    print('Admin user created successfully')
else:
    print('Admin user already exists')
"

# Populate with demo products
echo "🛍️ Adding demo products..."
python3 manage.py populate_products

# Create media directories
echo "📁 Creating media directories..."
mkdir -p media/products

# Collect static files
echo "📁 Collecting static files..."
python3 manage.py collectstatic --noinput

echo ""
echo "🎉 Setup completed successfully!"
echo "=============================================="
echo ""
echo "📋 Next steps:"
echo "1. Start the server: python3 manage.py runserver"
echo "2. Open your browser and go to: http://127.0.0.1:8000"
echo "3. Admin panel: http://127.0.0.1:8000/admin"
echo "   - Username: admin"
echo "   - Password: admin123"
echo ""
echo "🛍️ FashionHub is ready to use!"
echo "=============================================="