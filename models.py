from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship, declarative_base
import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    adoptions = relationship("Adoption", back_populates="user")

    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}', email='{self.email}')>"


class Pet(Base):
    __tablename__ = "pets"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    species = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    available = Column(Boolean, default=True)

    adoptions = relationship("Adoption", back_populates="pet")

    def __repr__(self):
        return f"<Pet(id={self.id}, name='{self.name}', species='{self.species}', age={self.age}, available={self.available})>"


class Adoption(Base):
    __tablename__ = "adoptions"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    pet_id = Column(Integer, ForeignKey("pets.id"))
    adoption_date = Column(DateTime, default=datetime.datetime.utcnow)

    user = relationship("User", back_populates="adoptions")
    pet = relationship("Pet", back_populates="adoptions")

    def __repr__(self):
        return f"<Adoption(id={self.id}, user_id={self.user_id}, pet_id={self.pet_id}, adoption_date={self.adoption_date})>"
