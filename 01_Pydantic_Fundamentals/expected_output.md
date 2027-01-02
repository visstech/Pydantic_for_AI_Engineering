# Lesson 01 – Expected Output

## Introduction to Pydantic: Data Validation in Python

**Channel:** A Model to Mission  
**Playlist:** Python Pydantic – From Beginner to Advanced  
**Lesson:** 01 – Introduction to Pydantic

---

## 1. Running main.py

Command:

```bash
python main.py
```

### Expected output – Valid customer data

```text
VALID CUSTOMER DATA
----------------------------------------
Validation Successful!
name='Arun' age=35 policy_number='POL12345' premium=15000.0
Age: 35
Age Type: <class 'int'>
```

### Explanation

- Customer name is valid.
- Age `"35"` is converted from string to integer.
- Policy number satisfies the minimum length requirement.
- Premium is converted from integer to float.
- Pydantic successfully creates the customer model.

**Important:** Pydantic supports type conversion for compatible input values under its default validation behaviour.

---

## 2. Running main.py – Invalid customer data

### Expected output

```text
INVALID CUSTOMER DATA
----------------------------------------
Validation Failed!
3 validation errors for InsuranceCustomer
age
  Input should be a valid integer, unable to parse string as an integer
policy_number
  String should have at least 5 characters
premium
  Input should be greater than 0
```

*Note: The complete error output may include additional information such as error types, input values, and documentation URLs. These details can vary slightly between Pydantic versions.*

### Explanation of validation errors

| Field | Invalid value | Reason |
|---|---|---|
| age | `"thirty"` | Cannot convert to integer |
| policy_number | `""` | Minimum 5 characters required |
| premium | `-5000` | Must be greater than zero |

**Key learning:** Pydantic can identify multiple validation errors in one validation attempt.

---

## 3. Running solutions.py

Command:

```bash
python solutions.py
```

### Exercise 1 – Create a Customer Model

Expected output:

```text
EXERCISE 1: CUSTOMER MODEL
--------------------------------------------------
Customer model created successfully!
```

**What we learned:**

- How to create a Pydantic model using `BaseModel`.
- How to define fields using Python type annotations.
- How to apply constraints using `Field`.

### Exercise 2 – Validate Valid Data

Expected output:

```text
EXERCISE 2: VALID CUSTOMER DATA
--------------------------------------------------
Validation Successful!
name='Senthil' age=30 policy_number='POL10001' premium=25000.0
Age: 30
Age Type: <class 'int'>
```

**What we learned:**

Pydantic converted the age from string to integer and successfully validated the customer data.

### Exercise 3 – Validate Invalid Age

Input:

```python
{
    "name": "Arun",
    "age": 15,
    "policy_number": "POL10002",
    "premium": 18000
}
```

Expected result:

```text
EXERCISE 3: INVALID AGE
--------------------------------------------------
Validation Failed!
```

The complete error should indicate that age must be greater than or equal to 18.

**What we learned:**

The `ge=18` constraint ensures that the customer's age cannot be below 18.

### Exercise 4 – Validate Invalid Premium

Input:

```python
{
    "name": "Kumar",
    "age": 35,
    "policy_number": "POL10003",
    "premium": -5000
}
```

Expected result:

```text
EXERCISE 4: INVALID PREMIUM
--------------------------------------------------
Validation Failed!
```

The complete error should indicate that premium must be greater than zero.

**What we learned:**

The `gt=0` constraint ensures that premium must be positive.

### Exercise 5 – Experiment with Type Conversion

Expected output:

```text
EXERCISE 5: TYPE CONVERSION
--------------------------------------------------
Validation Successful!
Age: 28
Age Type: <class 'int'>
Premium: 12000.0
Premium Type: <class 'float'>
```

**What we learned:**

- String `"28"` was converted to integer `28`.
- Integer `12000` was converted to float `12000.0`.

---

## 4. Important Pydantic Concepts Covered

| Concept | Meaning |
|---|---|
| `BaseModel` | Defines a Pydantic data model |
| `Field()` | Defines additional field constraints |
| `ge` | Greater than or equal to |
| `le` | Less than or equal to |
| `gt` | Greater than |
| `min_length` | Minimum string length |
| `model_validate()` | Validates input data and creates a model instance |
| `ValidationError` | Represents validation failures |
| Type coercion | Converts compatible input values to expected types |

---

## 5. Common Validation Errors

| Error type | Meaning |
|---|---|
| `int_parsing` | Input cannot be parsed as an integer |
| `greater_than_equal` | Value is below the minimum allowed |
| `greater_than` | Value is not greater than the specified limit |
| `string_too_short` | String is shorter than the required length |

---

## 6. Lesson Completion Checklist

- [ ] Understand what data validation means.
- [ ] Understand Python type hints.
- [ ] Understand why type hints alone do not enforce runtime validation.
- [ ] Create a Pydantic model using `BaseModel`.
- [ ] Apply constraints using `Field`.
- [ ] Validate valid customer data.
- [ ] Handle invalid data using `ValidationError`.
- [ ] Understand type conversion.
- [ ] Complete all five exercises.
- [ ] Try the additional learning challenges.

---

## 7. Final Learning Takeaway

**Never assume incoming data is correct. Validate it before relying on it.**

Pydantic helps Python developers build reliable applications by validating structured data against clearly defined rules.

---

**Next Lesson:** Lesson 02 – Pydantic BaseModel: Build Your First Data Model

A Model to Mission  
*Understand AI. Build What Matters.*