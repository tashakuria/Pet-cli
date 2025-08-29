from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User, Pet

# Setup DB
engine = create_engine("sqlite:///pet_adoption.db")
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

# Clear old data
session.query(User).delete()
session.query(Pet).delete()

# Add users
users = [
    User(name="Alice", email="alice@example.com"),
    User(name="Bob", email="bob@example.com")
]

# Add pets
pets = [
    Pet(name="Buddy", species="Dog", age=3, available=True),
    Pet(name="Mittens", species="Cat", age=2, available=True),
    Pet(name="Charlie", species="Parrot", age=1, available=True),
]

session.add_all(users + pets)
session.commit()
print("✅ Database seeded!")
