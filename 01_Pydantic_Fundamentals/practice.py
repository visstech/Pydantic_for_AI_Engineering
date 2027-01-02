
"""
A MODEL TO MISSION
PYDANTIC - LESSON 01 PRACTICE

Topic: Introduction to Data Validation

Instructions:
1. Complete each TODO.
2. Run the program.
3. Observe the validation results.
4. Try your own test cases.
"""

from pydantic import BaseModel, Field, ValidationError


# ==================================================
# EXERCISE 1: Create a Customer Model
# ==================================================

# TODO:
# Create a Pydantic model named Customer.
#
# Required fields:
# name          -> string
# age           -> integer, minimum 18
# policy_number -> string, minimum length 5
# premium       -> float, greater than zero


# Write your Customer model here


# ==================================================
# EXERCISE 2: Validate Valid Data
# ==================================================

valid_data = {
    "name": "Senthil",
    "age": "30",
    "policy_number": "POL10001",
    "premium": 25000
}

# TODO:
# 1. Create a Customer object using model_validate().
# 2. Print the validated customer.
# 3. Print the data type of age.


# Write your code here


# ==================================================
# EXERCISE 3: Validate Invalid Age
# ==================================================

invalid_age_data = {
    "name": "Arun",
    "age": 15,
    "policy_number": "POL10002",
    "premium": 18000
}

# TODO:
# Try validating this data.
# Catch ValidationError and print the error.


# Write your code here


# ==================================================
# EXERCISE 4: Validate Invalid Premium
# ==================================================

invalid_premium_data = {
    "name": "Kumar",
    "age": 35,
    "policy_number": "POL10003",
    "premium": -5000
}

# TODO:
# Try validating this data.
# Catch ValidationError and print the error.


# Write your code here


# ==================================================
# EXERCISE 5: Experiment with Type Conversion
# ==================================================

conversion_data = {
    "name": "Priya",
    "age": "28",
    "policy_number": "POL10004",
    "premium": 12000
}

# TODO:
# 1. Validate this data.
# 2. Print age.
# 3. Print the type of age.
# 4. Print premium.
# 5. Print the type of premium.


# Write your code here
