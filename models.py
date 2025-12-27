from tkinter import Checkbutton

from database import Base
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey


class Profile(Base):
    __tablename__ = "profile"
    id = Column(Integer, primary_key = True, index = True)
    parent1_fname = Column(String)
    parent1_lname = Column(String)
    email1 = Column(String, unique=True)
    parent2_fname = Column(String)
    parent2_lname = Column(String)
    email2 = Column(String, unique=True)
    phone1 = Column(String)
    phone2 = Column(String)
    #address = Column(String)
    #city = Column(String)
    #state = Column(String)
    #zip_code = Column(String)
    #emergency_contact_name = Column(String)
    #emergency_contact_phone = Column(String)
    #emergency_contact_relation = Column(String)
    #directory = Column(Boolean, default = False)
    #referral = Column(String)


class Child(Base):
    __tablename__ = "child"

    id = Column(Integer, primary_key = True, index = True)
    first_name = Column(String)
    last_name = Column(String)
    chinese_name = Column(String)
    gender = Column(String)
    dob = Column(String)
    med_cond = Column(String)
    allergies = Column(String)
    doc_name = Column(String)
    doc_phone = Column(String)
    med_insurance = Column(String)
    insurance_num = Column(String)
    family_id = Column(Integer, ForeignKey('profile.id'))
