# app/models.py
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login_manager
import enum

# Enum for Trip Types
class TripType(enum.Enum):
    CARPOOL = "Carpool"
    TAXI_POOL = "Taxi Pool"
    FAMILY_TRIP = "Family Trip"
    # PACKAGE_DELIVERY could be a flag on CARPOOL or a separate type if needed

# User Loader for Flask-Login
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True, nullable=False)
    email = db.Column(db.String(120), index=True, unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    # Add other fields like phone_number, profile_pic, rating etc.
    phone_number = db.Column(db.String(20), nullable=True)

    # Relationships
    trips_owned = db.relationship('Trip', backref='owner', lazy='dynamic', foreign_keys='Trip.owner_id')
    bookings = db.relationship('Booking', backref='passenger', lazy='dynamic', foreign_keys='Booking.user_id')
    packages_sent = db.relationship('Package', backref='sender', lazy='dynamic', foreign_keys='Package.sender_id')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

class Trip(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    owner_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    trip_type = db.Column(db.Enum(TripType), nullable=False)
    origin = db.Column(db.String(150), nullable=False)
    destination = db.Column(db.String(150), nullable=False)
    departure_time = db.Column(db.DateTime, index=True, nullable=False)
    total_seats = db.Column(db.Integer, nullable=False)
    seats_left = db.Column(db.Integer, nullable=False) # Initially same as total_seats
    # Optional fields
    price_per_seat = db.Column(db.Float, nullable=True)
    vehicle_details = db.Column(db.String(100), nullable=True)
    description = db.Column(db.Text, nullable=True)
    accepting_packages = db.Column(db.Boolean, default=False) # Specific flag for carpool package delivery
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='Upcoming') # e.g., Upcoming, In Progress, Completed, Cancelled

    # Relationships
    bookings = db.relationship('Booking', backref='trip', lazy='dynamic', cascade="all, delete-orphan")
    packages = db.relationship('Package', backref='trip', lazy='dynamic', cascade="all, delete-orphan")

    def update_seats_left(self):
        booked_seats = db.session.query(db.func.sum(Booking.seats_booked)).filter(Booking.trip_id == self.id).scalar() or 0
        self.seats_left = self.total_seats - booked_seats

    def __repr__(self):
        return f'<Trip {self.id}: {self.origin} to {self.destination} ({self.trip_type.value})>'

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False) # The passenger
    trip_id = db.Column(db.Integer, db.ForeignKey('trip.id'), nullable=False)
    seats_booked = db.Column(db.Integer, nullable=False, default=1)
    booking_time = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='Confirmed') # e.g., Confirmed, Cancelled

    def __repr__(self):
        return f'<Booking {self.id} by User {self.user_id} for Trip {self.trip_id}>'

class Package(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False) # The user sending the package
    trip_id = db.Column(db.Integer, db.ForeignKey('trip.id'), nullable=False) # The trip it's travelling on
    description = db.Column(db.String(200), nullable=False)
    receiver_name = db.Column(db.String(100), nullable=True) # Optional details
    receiver_phone = db.Column(db.String(20), nullable=True) # Optional details
    delivery_notes = db.Column(db.Text, nullable=True)
    # Optional fields
    price = db.Column(db.Float, nullable=True) # Agreed price with driver
    size = db.Column(db.String(50), nullable=True) # e.g., Small, Medium, Large
    status = db.Column(db.String(30), default='Pending Acceptance') # Pending, Accepted, In Transit, Delivered, Cancelled

    def __repr__(self):
        return f'<Package {self.id} by User {self.sender_id} on Trip {self.trip_id}>'