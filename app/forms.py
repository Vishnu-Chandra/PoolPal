# app/forms.py
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, IntegerField, TextAreaField, SelectField, DateTimeLocalField, FloatField
from wtforms.validators import DataRequired, Email, EqualTo, ValidationError, NumberRange, Optional
from app.models import User, TripType # Import TripType enum

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Sign In')

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    phone_number = StringField('Phone Number (Optional)')
    password = PasswordField('Password', validators=[DataRequired()])
    password2 = PasswordField(
        'Repeat Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')

    # Custom validators to check if username/email already exist
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user is not None:
            raise ValidationError('Please use a different username.')

    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user is not None:
            raise ValidationError('Please use a different email address.')

class TripForm(FlaskForm):
    trip_type = SelectField('Trip Type', choices=[(t.name, t.value) for t in TripType], validators=[DataRequired()])
    origin = StringField('Origin', validators=[DataRequired()])
    destination = StringField('Destination', validators=[DataRequired()])
    departure_time = DateTimeLocalField('Departure Time', format='%Y-%m-%dT%H:%M', validators=[DataRequired()])
    total_seats = IntegerField('Total Seats Available (excluding driver)', validators=[DataRequired(), NumberRange(min=1)])
    price_per_seat = FloatField('Price per Seat (Optional, 0 for free)', validators=[Optional()])
    vehicle_details = StringField('Vehicle Details (Optional)', validators=[Optional()])
    description = TextAreaField('Description / Notes (Optional)', validators=[Optional()])
    accepting_packages = BooleanField('Willing to Carry Packages? (Carpool Only)') # Show conditionally maybe
    submit = SubmitField('Create Trip')

class BookingForm(FlaskForm):
    seats_to_book = IntegerField('Number of Seats to Book', validators=[DataRequired(), NumberRange(min=1)], default=1)
    submit = SubmitField('Book Seat(s)')

class PackageForm(FlaskForm):
    description = StringField('Package Description', validators=[DataRequired()])
    size = StringField('Approximate Size (e.g., small box, envelope)', validators=[Optional()])
    receiver_name = StringField('Receiver Name (Optional)', validators=[Optional()])
    receiver_phone = StringField('Receiver Phone (Optional)', validators=[Optional()])
    delivery_notes = TextAreaField('Delivery Notes (Optional)', validators=[Optional()])
    agreed_price = FloatField('Agreed Price (Optional)', validators=[Optional()]) # Price agreed with driver
    submit = SubmitField('Request Package Delivery')