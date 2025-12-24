"""
Quick script to create an admin user
Run this after setting up the database
"""
from main import app, db, User
from werkzeug.security import generate_password_hash

def create_admin():
    with app.app_context():
        print("=== Create Admin User ===")
        username = input("Enter admin username: ")
        email = input("Enter admin email: ")
        password = input("Enter admin password: ")
        
        # Check if user already exists
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            print(f"\nUser with email {email} already exists!")
            make_admin = input("Make this user an admin? (yes/no): ")
            if make_admin.lower() == 'yes':
                existing_user.is_admin = True
                db.session.commit()
                print(f"✓ {email} is now an admin!")
            return
        
        # Create new admin user
        hashed_password = generate_password_hash(password)
        new_admin = User(
            username=username,
            email=email,
            password=hashed_password,
            is_admin=True
        )
        
        db.session.add(new_admin)
        db.session.commit()
        
        print(f"\n✓ Admin user created successfully!")
        print(f"Username: {username}")
        print(f"Email: {email}")
        print(f"You can now login with these credentials.")

if __name__ == "__main__":
    create_admin()
