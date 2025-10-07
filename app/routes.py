# app/routes.py
from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import current_user, login_required
from app import db
from urllib.parse import urlparse 
from app.models import User, Trip, Booking, Package, TripType,Package
from app.forms import TripForm, BookingForm, PackageForm
from datetime import datetime
from flask import abort


bp = Blueprint('main', __name__)

@bp.app_context_processor
def inject_trip_type():
    """Injects the TripType enum into the template context."""
    return dict(TripType=TripType)


@bp.route('/')
@bp.route('/index')
def index():
    upcoming_trips = Trip.query.filter(Trip.departure_time > datetime.utcnow(), Trip.status == 'Upcoming')\
                               .order_by(Trip.departure_time.asc()).limit(6).all()
    # No need to pass TripType manually here anymore
    return render_template('index.html', title='Home', trips=upcoming_trips)

@bp.route('/trips')
def list_trips():
    page = request.args.get('page', 1, type=int)
    trip_type_filter = request.args.get('type', None)

    query = Trip.query.filter(Trip.departure_time > datetime.utcnow(), Trip.status == 'Upcoming')

    if trip_type_filter and trip_type_filter != 'ALL':
        try:
             query = query.filter(Trip.trip_type == TripType[trip_type_filter])
        except KeyError:
            flash('Invalid trip type filter.', 'warning')

    trips = query.order_by(Trip.departure_time.asc()).paginate(page=page, per_page=10)

    # You can optionally REMOVE TripType=TripType from here, as the context processor handles it
    return render_template('list_trips.html', title='Available Trips', trips=trips, current_filter=trip_type_filter) 


@bp.route('/trip/new', methods=['GET', 'POST'])
@login_required
def create_trip():
    form = TripForm()
    if form.validate_on_submit():
        trip = Trip(
            owner_id=current_user.id,
            trip_type=TripType[form.trip_type.data], # Get enum from string
            origin=form.origin.data,
            destination=form.destination.data,
            departure_time=form.departure_time.data,
            total_seats=form.total_seats.data,
            seats_left=form.total_seats.data, # Initially all seats are available
            price_per_seat=form.price_per_seat.data,
            vehicle_details=form.vehicle_details.data,
            description=form.description.data,
            accepting_packages=(form.accepting_packages.data if TripType[form.trip_type.data] == TripType.CARPOOL else False)
        )
        db.session.add(trip)
        db.session.commit()
        flash('Your trip has been created!', 'success')
        return redirect(url_for('main.trip_detail', trip_id=trip.id))
    return render_template('create_trip.html', title='Create Trip', form=form)

@bp.route('/trip/<int:trip_id>', methods=['GET','POST'])  # Added methods=['GET']
def trip_detail(trip_id):
    if request.method == 'POST':
        # Handle form submission here if needed (e.g., booking or package request)
        pass
    trip = Trip.query.get_or_404(trip_id)
    booking_form = BookingForm()
    package_form = PackageForm()
    existing_booking = None
    if current_user.is_authenticated:
        existing_booking = Booking.query.filter_by(user_id=current_user.id, trip_id=trip.id).first()

    # No need to pass TripType manually here anymore
    return render_template('trip_detail.html', title='Trip Details', trip=trip, booking_form=booking_form, package_form=package_form, existing_booking=existing_booking)

@bp.route('/trip/<int:trip_id>/book', methods=['POST'])
@login_required
def book_trip(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    form = BookingForm() # Process the submitted booking form

    if form.validate_on_submit():
        seats_requested = form.seats_to_book.data

        # --- Simple Concurrency Check (better with DB-level lock or transaction) ---
        db.session.refresh(trip) # Get the latest state from DB
        if trip.owner_id == current_user.id:
             flash('You cannot book your own trip.', 'warning')
             return redirect(url_for('main.trip_detail', trip_id=trip.id))

        if Booking.query.filter_by(user_id=current_user.id, trip_id=trip.id).first():
            flash('You have already booked a seat on this trip.', 'warning')
            return redirect(url_for('main.trip_detail', trip_id=trip.id))

        if trip.seats_left >= seats_requested:
            booking = Booking(user_id=current_user.id, trip_id=trip.id, seats_booked=seats_requested)
            trip.seats_left -= seats_requested # Update seats_left
            db.session.add(booking)
            # db.session.add(trip) # Not strictly needed if relationship updates seats_left correctly, but good practice
            db.session.commit()
            flash(f'Successfully booked {seats_requested} seat(s) on the trip!', 'success')
        else:
            flash(f'Not enough seats available. Only {trip.seats_left} left.', 'danger')
        # --- End Concurrency Check ---

        return redirect(url_for('main.trip_detail', trip_id=trip.id))
    else:
        # If form validation fails (though simple here), redirect back with flash message or render detail page again
        flash('Invalid booking request.', 'danger')
        return redirect(url_for('main.trip_detail', trip_id=trip.id))


@bp.route('/trip/<int:trip_id>/add_package', methods=['POST'])
@login_required
def add_package(trip_id):
    trip = Trip.query.get_or_404(trip_id)
    form = PackageForm()

    if trip.trip_type != TripType.CARPOOL or not trip.accepting_packages:
        flash('Packages can only be added to Carpool trips that accept them.', 'warning')
        return redirect(url_for('main.trip_detail', trip_id=trip_id))

    if trip.owner_id == current_user.id:
        flash('You cannot add a package to your own trip this way.', 'warning')
        return redirect(url_for('main.trip_detail', trip_id=trip.id))

    if form.validate_on_submit():
        package = Package(
            sender_id=current_user.id,
            trip_id=trip.id,
            description=form.description.data,
            size=form.size.data,
            receiver_name=form.receiver_name.data,
            receiver_phone=form.receiver_phone.data,
            delivery_notes=form.delivery_notes.data,
            price=form.agreed_price.data
            # Status defaults to 'Pending Acceptance'
        )
        db.session.add(package)
        db.session.commit()
        flash('Package delivery requested. The driver will need to confirm.', 'success')
        return redirect(url_for('main.trip_detail', trip_id=trip.id))
    else:
        # Handle form errors - maybe render trip_detail again showing errors
        flash('Invalid package details. Please check the form.', 'danger')
        # You might want to render the trip_detail template again, passing the form with errors
        # return render_template('trip_detail.html', title='Trip Details', trip=trip, booking_form=BookingForm(), package_form=form) # Pass back the invalid form
        return redirect(url_for('main.trip_detail', trip_id=trip_id)) # Simple redirect for now

# --- Routes for User's perspective ---

@bp.route('/my_trips')
@login_required
def my_trips():
    page = request.args.get('page', 1, type=int)
    trips = Trip.query.filter_by(owner_id=current_user.id)\
                      .order_by(Trip.departure_time.desc())\
                      .paginate(page=page, per_page=10)
    # No need to pass TripType manually here anymore (it's used in the template)
    return render_template('my_trips.html', title='My Created Trips', trips=trips)


@bp.route('/my_bookings')
@login_required
def my_bookings():
    page = request.args.get('page', 1, type=int)
    # Need datetime available in template for comparison
    now = datetime.utcnow()
    bookings = Booking.query.filter_by(user_id=current_user.id)\
                           .join(Trip)\
                           .order_by(Trip.departure_time.desc())\
                           .paginate(page=page, per_page=10)
    # No need to pass TripType manually here anymore
    # Pass 'now' for comparison in the template
    return render_template('my_bookings.html', title='My Booked Trips', bookings=bookings, datetime=datetime)

# --- Add routes for cancelling bookings, managing packages (accept/reject by driver), cancelling trips etc. ---
# Example: Cancel Booking
@bp.route('/booking/<int:booking_id>/cancel', methods=['POST'])
@login_required
def cancel_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    if booking.user_id != current_user.id:
        abort(403) # Forbidden

    trip = booking.trip # Get associated trip
    seats_freed = booking.seats_booked

    # --- Simple Concurrency ---
    db.session.refresh(trip)
    booking.status = 'Cancelled'
    trip.seats_left += seats_freed
    db.session.delete(booking) # Or just update status if you want to keep history
    db.session.commit()
    # --- End Concurrency ---

    flash('Your booking has been cancelled.', 'success')
    # Redirect to where user came from, or to my_bookings
    referer = request.headers.get("Referer")
    if referer and urlparse(referer).path == url_for('main.trip_detail', trip_id=trip.id):
         return redirect(url_for('main.trip_detail', trip_id=trip.id))
    return redirect(url_for('main.my_bookings'))


# --- NEW ROUTE for Accepting Packages ---
@bp.route('/package/<int:package_id>/accept', methods=['POST'])
@login_required
def accept_package(package_id):
    """Allows the trip owner to accept a pending package."""
    package = Package.query.get_or_404(package_id)
    trip = package.trip # Assumes the relationship 'trip' is defined in the Package model

    # Security Check: Ensure the logged-in user owns the trip this package belongs to
    if trip.owner_id != current_user.id:
        flash('You do not have permission to manage this package.', 'danger')
        abort(403) # Forbidden

    # Check if package is in the correct state to be accepted
    if package.status == 'Pending Acceptance':
        try:
            package.status = 'Accepted' # Update the status
            db.session.add(package) # Stage the change
            db.session.commit() # Save the change to the database
            flash(f'Package request "{package.description[:30]}..." has been accepted!', 'success')
        except Exception as e:
            db.session.rollback() # Rollback in case of error
            flash(f'Error accepting package: {str(e)}', 'danger')
    elif package.status == 'Accepted':
         flash('This package has already been accepted.', 'info')
    else:
         flash(f'Cannot accept package with status: {package.status}', 'warning')

    # Redirect back to the trip detail page
    return redirect(url_for('main.trip_detail', trip_id=trip.id))



# --- You might also want Reject and other status updates ---
# Example Reject route (add this too if needed)
@bp.route('/package/<int:package_id>/reject', methods=['POST'])
@login_required
def reject_package(package_id):
    package = Package.query.get_or_404(package_id)
    trip = package.trip
    if trip.owner_id != current_user.id:
        abort(403)

    if package.status == 'Pending Acceptance':
        try:
            package.status = 'Rejected' # Or maybe delete the request? Your choice.
            db.session.add(package)
            db.session.commit()
            flash(f'Package request "{package.description[:30]}..." has been rejected.', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error rejecting package: {str(e)}', 'danger')
    else:
         flash(f'Cannot reject package with status: {package.status}', 'warning')

    return redirect(url_for('main.trip_detail', trip_id=trip.id))



# --- NEW ROUTE for My Sent Packages ---
@bp.route('/my_packages')
@login_required
def my_packages():
    """Displays packages requested by the current user."""
    page = request.args.get('page', 1, type=int)

    # Query packages sent by the current user, joining with Trip to get trip details
    packages_query = Package.query.filter_by(sender_id=current_user.id)\
                                 .join(Trip, Package.trip_id == Trip.id)\
                                 .order_by(Trip.departure_time.desc()) # Order by trip departure date

    packages = packages_query.paginate(page=page, per_page=10) # Use pagination

    return render_template('my_packages.html',
                           title='My Sent Packages',
                           packages=packages)