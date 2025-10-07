# run.py
from app import create_app, db
from app.models import User, Trip # Import models to make sure they are known for db creation/migration

app = create_app()

# This context allows you to use flask shell and interact with db easily
@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User, 'Trip': Trip}

if __name__ == '__main__':
    # Optional: Create DB tables if they don't exist (simple setup)
    # For production/complex apps, use Flask-Migrate
    with app.app_context():
        # db.drop_all() # Use cautiously during development to reset
        db.create_all()
    app.run(debug=True) # debug=True for development ONLY