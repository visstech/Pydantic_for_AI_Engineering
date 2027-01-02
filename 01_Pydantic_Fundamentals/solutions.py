
"""
A MODEL TO MISSION
PYDANTIC - LESSON 01 SOLUTIONS

Topic: Introduction to Data Validation

This file contains solutions for all five exercises
provided in practice.py.
"""

from pydantic import BaseModel, Field, ValidationError


# ==================================================
# EXERCISE 1: Create a Customer Model
# ==================================================

class Customer(BaseModel):

    name: str

    age: int = Field(ge=18)

    policy_number: str = Field(min_length=5)

    premium: float = Field(gt=0)


print("\nEXERCISE 1: CUSTOMER MODEL")
print("-" * 50)

print("Customer model created successfully!")


# ==================================================
# EXERCISE 2: Validate Valid Data
# ==================================================

print("\nEXERCISE 2: VALID CUSTOMER DATA")
print("-" * 50)

valid_data = {
    "name": "Senthil",
    "age": "30",
    "policy_number": "POL10001",
    "premium": 25000
}

try:

    customer = Customer.model_validate(valid_data)

    print("Validation Successful!")
    print(customer)

    print("Age:", customer.age)
    print("Age Type:", type(customer.age))

except ValidationError as error:

    print("Validation Failed!")
    print(error)


# ==================================================
# EXERCISE 3: Validate Invalid Age
# ==================================================

print("\nEXERCISE 3: INVALID AGE")
print("-" * 50)

invalid_age_data = {
    "name": "Arun",
    "age": 15,
    "policy_number": "POL10002",
    "premium": 18000
}

try:

    customer = Customer.model_validate(invalid_age_data)

    print("Validation Successful!")
    print(customer)

except ValidationError as error:

    print("Validation Failed!")
    print(error)


# ==================================================
# EXERCISE 4: Validate Invalid Premium
# ==================================================

print("\nEXERCISE 4: INVALID PREMIUM")
print("-" * 50)

invalid_premium_data = {
    "name": "Kumar",
    "age": 35,
    "policy_number": "POL10003",
    "premium": -5000
}

try:

    customer = Customer.model_validate(invalid_premium_data)

    print("Validation Successful!")
    print(customer)

except ValidationError as error:

    print("Validation Failed!")
    print(error)


# ==================================================
# EXERCISE 5: Experiment with Type Conversion
# ==================================================

print("\nEXERCISE 5: TYPE CONVERSION")
print("-" * 50)

conversion_data = {
    "name": "Priya",
    "age": "28",
    "policy_number": "POL10004",
    "premium": 12000
}

try:

    customer = Customer.model_validate(conversion_data)

    print("Validation Successful!")

    print("Age:", customer.age)
    print("Age Type:", type(customer.age))

    print("Premium:", customer.premium)
    print("Premium Type:", type(customer.premium))

except ValidationError as error:

    print("Validation Failed!")
    print(error)


# ==================================================
# END OF LESSON 01 SOLUTIONS
# ==================================================

print("\n" + "=" * 50)
print("LESSON 01 COMPLETED!")
print("Keep Practising - A Model to Mission")
print("=" * 50)
