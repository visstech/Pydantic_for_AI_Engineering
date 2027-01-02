
from pydantic import BaseModel, Field, ValidationError


# --------------------------------------------------
# 1. Create an Insurance Customer Model
# --------------------------------------------------

class InsuranceCustomer(BaseModel):

    name: str

    age: int = Field(ge=18, le=100)

    policy_number: str = Field(min_length=5)

    premium: float = Field(gt=0)


# --------------------------------------------------
# 2. Test Valid Customer Data
# --------------------------------------------------

print("\nVALID CUSTOMER DATA")
print("-" * 40)

valid_customer = {
    "name": "Arun",
    "age": "35",
    "policy_number": "POL12345",
    "premium": 15000
}

try:
    customer = InsuranceCustomer.model_validate(valid_customer)

    print("Validation Successful!")
    print(customer)

    print("Age:", customer.age)
    print("Age Type:", type(customer.age))

except ValidationError as error:
    print(error)


# --------------------------------------------------
# 3. Test Invalid Customer Data
# --------------------------------------------------

print("\nINVALID CUSTOMER DATA")
print("-" * 40)

invalid_customer = {
    "name": "Arun",
    "age": "thirty",
    "policy_number": "",
    "premium": -5000
}

try:
    customer = InsuranceCustomer.model_validate(invalid_customer)

    print("Validation Successful!")
    print(customer)

except ValidationError as error:
    print("Validation Failed!")
    print(error)
