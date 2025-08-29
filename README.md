# 🐾 Pet Adoption CLI

A simple command-line application for managing pet adoptions.  
Built with **Python 3**, **SQLAlchemy ORM**, and **SQLite**.  

---

## Features
- Adopt a pet (pets become unavailable once adopted)  
- Add a new pet to the system  
- View adoption history (who adopted which pet and when)  
- Search pets by species  
- Delete a user (removes user and their adoption records)  
- Exit the application  

---

## Setup 

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd pet_adoption_cli

2. **Install dependencies**
pipenv install sqlalchemy

3. **Activate the virtual environment**
pipenv shell

4. **Seed the database**
python seed.py

5. **Run the CLI**
python cli.py

## Debug Mode
For development and testing: python debug.py


Copyright © Tasha 2025
