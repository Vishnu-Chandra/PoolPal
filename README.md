# 🚗 PoolPal Project

A comprehensive Flask-based ride-sharing platform that connects drivers and passengers for various types of trips, including carpooling, taxi pooling, family trips, and package delivery services.Platform simplifies shared travel by connecting people going in the same direction. 

![Flask](https://img.shields.io/badge/Flask-2.3.3-00C7B7?style=for-the-badge&logo=flask&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.7+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

## 🎯 Objectives

- **🌱 Promote cost-effective and eco-friendly travel** - Make shared transportation accessible and affordable for everyone
- **🚗 Reduce traffic congestion and carbon emissions** - Contribute to environmental sustainability through efficient ride sharing
- **🤝 Foster trust and collaboration among commuters** - Build a community of reliable drivers and passengers
- **🔒 Provide a secure and user-friendly interface** - Ensure safe and seamless booking and coordination experiences

## ✨ Features

### 🔐 User Management
- **Secure Authentication**: User registration and login with password hashing
- **Profile Management**: User profiles with username, email, and phone number
- **Session Management**: Persistent login sessions with "Remember Me" functionality
- **Security**: Protection against common vulnerabilities (CSRF, SQL injection)

### 🚗 Trip Management
- **Multiple Trip Types**:
  - 🚙 **Carpool**: Cost-effective shared rides with package delivery options
  - 🚕 **Taxi Pool**: Shared taxi services for urban commuting
  - 👨‍👩‍👧‍👦 **Family Trip**: Group travel for families and friends
- **Trip Creation**: Easy trip setup with origin, destination, departure time, and pricing
- **Seat Management**: Dynamic seat availability tracking
- **Trip Filtering**: Filter trips by type and availability
- **Real-time Updates**: Live seat availability updates

### 📅 Booking System
- **Smart Booking**: Book multiple seats with availability validation
- **Booking Management**: View, modify, and cancel bookings
- **Conflict Prevention**: Users cannot book their own trips
- **Duplicate Prevention**: One booking per user per trip
- **Automatic Seat Updates**: Real-time seat count management

### 📦 Package Delivery Service
- **Package Requests**: Send packages through carpool trips
- **Driver Approval**: Trip owners can accept or reject package deliveries
- **Package Tracking**: Monitor package status (Pending, Accepted, In Transit, Delivered)
- **Detailed Information**: Package descriptions, receiver details, and delivery notes
- **Flexible Pricing**: Negotiable delivery fees between sender and driver

### 📱 User Dashboard
- **My Trips**: View and manage created trips
- **My Bookings**: Track all booked rides with trip details
- **My Packages**: Monitor sent and received packages
- **Trip History**: Complete trip and booking history

### 🎨 Modern UI/UX
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile
- **Premium Styling**: Modern gradient designs with glass morphism effects
- **Interactive Elements**: Smooth animations and transitions
- **Bootstrap Integration**: Professional and accessible interface
- **Error Handling**: User-friendly error pages (404, 500)

### 🔧 Technical Features
- **Database Migrations**: Flask-Migrate for schema management
- **Form Validation**: Comprehensive client and server-side validation
- **Pagination**: Efficient handling of large data sets
- **Environment Configuration**: Secure configuration management
- **Modular Architecture**: Clean separation of concerns

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd share_ride_project
   ```

2. **Create and activate virtual environment**:
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate virtual environment
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   # Copy the example environment file
   cp env.example .env
   
   # Edit .env file with your configuration
   # SECRET_KEY=your-secret-key-here
   # DATABASE_URL=sqlite:///app.db
   ```

5. **Initialize the database**:
   ```bash
   python run.py
   ```

6. **Run the application**:
   ```bash
   python run.py
   ```

7. **Access the application**:
   Open your browser and navigate to `http://localhost:5000`

## 📁 Project Structure

```
share_ride_project/
├── app/                          # Main application package
│   ├── __init__.py              # Application factory
│   ├── auth.py                  # Authentication routes (login, register, logout)
│   ├── forms.py                 # WTForms definitions for all forms
│   ├── models.py                # Database models (User, Trip, Booking, Package)
│   ├── routes.py                # Main application routes
│   ├── app.db                   # SQLite database (auto-generated)
│   ├── static/                  # Static assets
│   │   ├── css/
│   │   │   └── style.css        # Premium styling with gradients and animations
│   │   ├── js/
│   │   │   └── navbar.js        # Interactive navigation
│   │   └── logo.png             # Application logo
│   └── templates/               # Jinja2 templates
│       ├── base.html            # Base template with navigation
│       ├── index.html           # Homepage with featured trips
│       ├── login.html           # User login form
│       ├── register.html        # User registration form
│       ├── create_trip.html     # Trip creation form
│       ├── list_trips.html      # Browse all available trips
│       ├── trip_detail.html     # Individual trip details and booking
│       ├── my_trips.html        # User's created trips
│       ├── my_bookings.html     # User's booked trips
│       ├── my_packages.html     # User's package requests
│       ├── _trip_card.html      # Reusable trip card component
│       └── errors/              # Error page templates
│           ├── 404.html         # Page not found
│           └── 500.html         # Server error
├── migrations/                  # Database migration files
├── venv/                       # Virtual environment (excluded from git)
├── config.py                   # Application configuration
├── run.py                      # Application entry point
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git ignore rules
├── env.example                 # Environment variables template
└── README.md                   # Project documentation
```

## 🛠️ Technologies Used

### Backend
- **Flask 2.3.3**: Lightweight web framework
- **Flask-SQLAlchemy**: Database ORM for easy database operations
- **Flask-WTF**: Secure form handling with CSRF protection
- **Flask-Login**: User session management
- **Flask-Migrate**: Database schema migration management
- **Werkzeug**: Security utilities for password hashing
- **python-dotenv**: Environment variable management

### Frontend
- **Bootstrap 5**: Responsive CSS framework
- **Custom CSS**: Premium styling with gradients and animations
- **JavaScript**: Interactive user interface elements
- **Jinja2**: Template engine for dynamic content

### Database
- **SQLite**: Lightweight database for development
- **SQLAlchemy**: Advanced database operations and relationships

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root with the following variables:

```env
# Flask Configuration
SECRET_KEY=your-very-secret-key-here
DATABASE_URL=sqlite:///app.db

# Optional Configuration
FLASK_ENV=development
FLASK_DEBUG=True
```

### Database Configuration
- **Development**: Uses SQLite database (`app.db`)
- **Production**: Supports PostgreSQL, MySQL, and other databases
- **Migrations**: Use Flask-Migrate for schema changes

## 🎯 Key Features Explained

### Trip Types
1. **Carpool**: Cost-effective shared rides where passengers split fuel costs
2. **Taxi Pool**: Shared taxi services for urban commuting
3. **Family Trip**: Group travel for families and friends

### Package Delivery
- Only available for Carpool trips
- Trip owners can choose to accept packages
- Package status tracking from request to delivery
- Flexible pricing between sender and driver

### Security Features
- Password hashing with Werkzeug
- CSRF protection on all forms
- SQL injection prevention with SQLAlchemy ORM
- Secure session management
- Input validation and sanitization

## 🚀 Deployment

### Production Deployment
1. Set `FLASK_ENV=production` in environment variables
2. Use a production WSGI server (Gunicorn, uWSGI)
3. Set up a production database (PostgreSQL recommended)
4. Configure reverse proxy (Nginx)
5. Set up SSL certificates
6. Use environment variables for sensitive configuration

### Docker Deployment (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "run.py"]
```

**Made with ❤️ using Flask**
