from app import create_app, db
from app.models import Task

app = create_app()

with app.app_context():
    print("Creating database tables...")
    db.drop_all()
    db.create_all()
    print("Database tables created successfully!")
    print(f"Database location: {app.config['SQLALCHEMY_DATABASE_URI']}")
