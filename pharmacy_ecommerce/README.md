# PharmaCare - Pharmacy E-commerce System

A comprehensive Django-based e-commerce platform specifically designed for pharmacy and healthcare products. This system provides a complete online pharmacy solution with modern UI, secure transactions, and comprehensive product management.

## 🚀 Features

### Core Functionality
- **Product Management**: Comprehensive catalog with categories, search, and filtering
- **User Authentication**: Registration, login, and profile management
- **Shopping Cart**: Add, update, and remove items with real-time calculations
- **Checkout Process**: Secure checkout with address and payment information
- **Order Management**: Order tracking and history
- **Admin Panel**: Complete administrative interface for managing products, orders, and users

### Pharmacy-Specific Features
- **Prescription Management**: Upload and manage prescription requirements
- **Medicine Categories**: Organized product categories for easy navigation
- **Stock Management**: Real-time inventory tracking
- **Prescription Requirements**: Products marked as prescription-required or controlled substances
- **Product Information**: Detailed medicine information including dosage, ingredients, side effects
- **Review System**: Customer reviews and ratings for products

### Technical Features
- **Responsive Design**: Mobile-first responsive UI using Bootstrap 5
- **Modern UI/UX**: Clean, professional design with intuitive navigation
- **Search Functionality**: Advanced search with suggestions and filters
- **Security**: CSRF protection, secure authentication, and data validation
- **SEO Friendly**: Clean URLs and proper meta tags
- **Performance**: Optimized queries and caching-ready structure

## 🛠️ Technology Stack

- **Backend**: Django 5.2.6 (Python)
- **Database**: SQLite (development) / PostgreSQL (production ready)
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Icons**: Font Awesome 6
- **Image Processing**: Pillow
- **Authentication**: Django's built-in authentication system

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment (recommended)

## 🔧 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd pharmacy_ecommerce
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup
```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser
```

### 5. Collect Static Files
```bash
python manage.py collectstatic
```

### 6. Run Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 🗂️ Project Structure

```
pharmacy_ecommerce/
├── pharmacy_ecommerce/          # Main project directory
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL configuration
│   └── wsgi.py                 # WSGI configuration
├── pharmacy/                   # Main application
│   ├── models.py              # Database models
│   ├── views.py               # View functions
│   ├── urls.py                # App URL configuration
│   ├── admin.py               # Admin configuration
│   ├── forms.py               # Form definitions
│   └── templates/             # HTML templates
│       └── pharmacy/
│           ├── base.html      # Base template
│           ├── home.html      # Homepage
│           ├── products.html  # Product listing
│           ├── product_detail.html
│           ├── cart.html      # Shopping cart
│           ├── checkout.html  # Checkout page
│           ├── login.html     # Login page
│           └── register.html  # Registration page
├── static/                    # Static files
│   ├── css/
│   ├── js/
│   └── images/
├── media/                     # User uploaded files
├── requirements.txt           # Python dependencies
└── README.md                 # This file
```

## 📊 Database Models

### Core Models
- **Category**: Product categories (Pain Relief, Vitamins, etc.)
- **Product**: Medicine/product information with pricing, stock, and details
- **Customer**: Extended user profile with address and contact information
- **Cart**: Shopping cart items for each customer
- **Order & OrderItem**: Order management and line items
- **Review**: Product reviews and ratings
- **Prescription**: Prescription upload and management
- **Coupon**: Discount codes and promotions

## 🔐 Admin Panel

Access the admin panel at `http://127.0.0.1:8000/admin/` using the superuser credentials.

### Admin Features:
- Product management with image uploads
- Category management
- Order tracking and status updates
- Customer management
- Prescription review and approval
- Coupon code management
- Review moderation

## 🎨 Customization

### Adding New Product Categories
1. Go to Admin Panel → Categories
2. Add new category with name, slug, and optional image
3. Products can then be assigned to this category

### Customizing Appearance
- Edit `static/css/custom.css` for styling changes
- Modify templates in `pharmacy/templates/pharmacy/`
- Update `static/js/main.js` for JavaScript functionality

### Adding New Features
1. Create new models in `pharmacy/models.py`
2. Create and run migrations
3. Add views in `pharmacy/views.py`
4. Create templates
5. Update URL configurations

## 🚀 Deployment

### Production Settings
1. Set `DEBUG = False` in settings.py
2. Configure `ALLOWED_HOSTS`
3. Set up proper database (PostgreSQL recommended)
4. Configure static file serving
5. Set up media file handling
6. Configure email settings for notifications

### Environment Variables
Create a `.env` file for sensitive settings:
```
SECRET_KEY=your-secret-key
DEBUG=False
DATABASE_URL=your-database-url
EMAIL_HOST=your-email-host
EMAIL_HOST_USER=your-email
EMAIL_HOST_PASSWORD=your-password
```

## 🔒 Security Features

- CSRF protection on all forms
- SQL injection prevention through Django ORM
- XSS protection with template auto-escaping
- Secure password hashing
- Session security
- File upload validation

## 📱 Mobile Responsiveness

The application is fully responsive and optimized for:
- Desktop computers
- Tablets
- Mobile phones
- Various screen sizes and orientations

## 🧪 Testing

Run tests with:
```bash
python manage.py test
```

## 📈 Performance Optimization

- Database query optimization with `select_related` and `prefetch_related`
- Static file compression ready
- Image optimization with Pillow
- Caching framework ready
- Pagination for large datasets

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the Django documentation
- Review the code comments for implementation details

## 🔄 Updates and Maintenance

### Regular Maintenance Tasks:
- Update Django and dependencies regularly
- Monitor security advisories
- Backup database regularly
- Review and update product information
- Monitor server performance

### Version History:
- v1.0.0: Initial release with core e-commerce functionality
- Features: Product catalog, cart, checkout, user management, admin panel

## 🎯 Future Enhancements

Potential features for future versions:
- Payment gateway integration (Stripe, PayPal)
- Email notifications for orders
- SMS notifications
- Advanced reporting and analytics
- Multi-language support
- API for mobile app integration
- Inventory management alerts
- Prescription verification system
- Telemedicine integration

---

**PharmaCare** - Making healthcare accessible through technology. 💊🏥