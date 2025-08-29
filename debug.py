import ipdb
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User, Pet, Adoption

# DB setup
engine = create_engine("sqlite:///pet_adoption.db")
Session = sessionmaker(bind=engine)
session = Session()

# Reseed helper
def reseed():
    """Clear all data and reseed the database with sample users and pets."""
    session.query(Adoption).delete()
    session.query(User).delete()
    session.query(Pet).delete()
    session.commit()

    # Add users
    users = [
        User(name="Alice", email="alice@example.com"),
        User(name="Bob", email="bob@example.com")
    ]
    session.add_all(users)

    # Add pets
    pets = [
        Pet(name="Buddy", species="Dog", age=3, available=True),
        Pet(name="Mittens", species="Cat", age=2, available=True),
        Pet(name="Charlie", species="Parrot", age=1, available=True),
    ]
    session.add_all(pets)

    session.commit()
    print("Database reseeded!")

print("Debug mode: session, User, Pet, Adoption are available")
print("Tip: call reseed() to reset the database")
ipdb.set_trace()

