from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, User, Pet, Adoption
from helpers import print_menu

engine = create_engine("sqlite:///pet_adoption.db")
Session = sessionmaker(bind=engine)
session = Session()

def adopt_pet():
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    user = session.query(User).filter_by(email=email).first()
    if not user:
        user = User(name=name, email=email)
        session.add(user)
        session.commit()
        print(f"Registered new user: {user.name}")

    pets = session.query(Pet).filter_by(available=True).all()
    if not pets:
        print("No pets available for adoption.")
        return

    print("\nAvailable Pets:")
    for pet in pets:
        print(f"{pet.id}. {pet.name} ({pet.species}, {pet.age} yrs)")

    try:
        pet_id = int(input("Enter the ID of the pet you want to adopt: "))
        pet = session.query(Pet).filter_by(id=pet_id, available=True).first()  # FIX: safer query
        if not pet:
            print("Invalid choice.")
            return
        adoption = Adoption(user_id=user.id, pet_id=pet.id)
        pet.available = False
        session.add(adoption)
        session.commit()
        print(f"{user.name} adopted {pet.name}!")
    except ValueError:
        print("Invalid input, please enter a number.")

def add_pet():
    try:
        name = input("Enter pet name: ")
        species = input("Enter species: ")
        age = int(input("Enter age: "))
        new_pet = Pet(name=name, species=species.capitalize(), age=age, available=True)  # FIX: capitalize species
        session.add(new_pet)
        session.commit()
        print(f"Added {new_pet.name} the {new_pet.species}!")
    except ValueError:
        print("Age must be a number.")

def view_adoption_history():
    adoptions = session.query(Adoption).all()
    if not adoptions:
        print("No adoption history found.")
        return
    for adoption in adoptions:
        user = session.query(User).get(adoption.user_id)
        pet = session.query(Pet).get(adoption.pet_id)
        print(f"{user.name} adopted {pet.name} ({pet.species}) on {adoption.adoption_date}")

def search_pets_by_species():
    species = input("Enter species to search for: ")
    pets = session.query(Pet).filter_by(species=species.capitalize()).all()
    if not pets:
        print("⚠️ No pets found for that species.")
        return
    for pet in pets:
        status = "Available" if pet.available else "Adopted"
        print(f"{pet.id}. {pet.name} ({pet.species}, {pet.age} yrs) - {status}")


def delete_user():
    email = input("Enter the email of the user to delete: ")
    user = session.query(User).filter_by(email=email).first()
    
    if not user:
        print("No user found with that email.")
        return
    
    # Delete their adoptions first (to avoid foreign key issues)
    session.query(Adoption).filter_by(user_id=user.id).delete()
    
    # Delete the user
    session.delete(user)
    session.commit()
    
    print(f"🗑️ User {user.name} ({user.email}) and their adoptions have been deleted.")
def main():
    while True:
        print_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            adopt_pet()
        elif choice == "2":
            add_pet()
        elif choice == "3":
            view_adoption_history()
        elif choice == "4":
            search_pets_by_species()
        elif choice == "5":
            delete_user()
        elif choice == "6":
            print("Goodbye! 🐾")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
