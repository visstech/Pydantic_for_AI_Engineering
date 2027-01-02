# Lesson 01 – Introduction to Pydantic

## Why Does Python Need Data Validation?

Welcome to the first lesson of **Python Pydantic – From Beginner to Advanced**, part of the AI Engineering learning series by **A Model to Mission**.

In this lesson, we explore why data validation is important in Python, understand the limitations of Python type hints, and learn how Pydantic helps us build reliable applications.

We will use a practical insurance customer registration example throughout this lesson.

---

## Learning Objectives

By completing this lesson, you will understand:

- What data validation means and why it is important.
- Why ordinary Python dictionaries can contain invalid data.
- The difference between Python type hints and runtime validation.
- What Pydantic is and how it works.
- How to create a Pydantic model using `BaseModel`.
- How to define validation constraints using `Field`.
- How to validate incoming data using `model_validate()`.
- How to handle validation errors using `ValidationError`.
- How Pydantic performs type conversion.

---

## Technologies Used

| Technology | Version |
|---|---|
| Python | 3.12+ |
| Pydantic | 2.13+ |
| Editor | VS Code (recommended) |

This lesson uses Pydantic v2 syntax and APIs.

---

## Project Structure

```text
Lesson_01_Introduction_to_Pydantic/
│
├── README.md
├── main.py
├── practice.py
├── solutions.py
├── Learning challenges.txt
├── Before running.txt
└── expected_output.md
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Complete demonstration of Pydantic data validation |
| `practice.py` | Exercises for learners to complete |
| `solutions.py` | Complete solutions with explanations |
| `Learning challenges.txt` | Additional experiments and challenges |
| `Before running.txt` | Installation and execution instructions |
| `expected_output.md` | Expected results and explanations |

---

## Installation and Setup

### Step 1 – Install Python

Make sure Python 3.12 or later is installed.

Verify your Python version:

```bash
python --version
```

### Step 2 – Create a Virtual Environment

It is recommended to use a virtual environment for your project.

```bash
python -m venv pydantic_env
```

Activate it on Windows PowerShell:

```powershell
.\pydantic_env\Scripts\Activate.ps1
```

### Step 3 – Install Pydantic

```bash
python -m pip install "pydantic>=2.13,<3.0"
```

Verify the installation:

```bash
python -c "import pydantic; print(pydantic.__version__)"
```

---

## Run the Examples

Open the lesson folder in VS Code or your terminal.

### 1. Run the main demonstration

```bash
python main.py
```

This demonstrates:

- Valid customer data.
- Automatic type conversion.
- Invalid customer data.
- Multiple validation errors.

### 2. Complete the practice exercises

```bash
python practice.py
```

Open `practice.py` and complete all sections marked `TODO`.

Try to solve the exercises independently before checking the solutions.

### 3. Check the solutions

```bash
python solutions.py
```

Compare your implementation with the completed solutions.

### 4. Review expected outputs

Open:

```text
expected_output.md
```

Use this document to understand the expected results and validation errors.

---

## Practical Example – Insurance Customer Validation

Throughout this lesson, we use an insurance customer registration example.

Our model contains the following fields:

| Field | Data Type | Validation Rule |
|---|---|---|
| name | str | Must be text |
| age | int | Between 18 and 100 in the main demonstration |
| policy_number | str | Minimum 5 characters |
| premium | float | Greater than zero |

Example:

```python
from pydantic import BaseModel, Field

class InsuranceCustomer(BaseModel):

    name: str
    age: int = Field(ge=18, le=100)
    policy_number: str = Field(min_length=5)
    premium: float = Field(gt=0)
```

Pydantic validates incoming data against the model's field types and constraints.

---

## Key Concepts Covered

| Concept | Description |
|---|---|
| `BaseModel` | Base class for defining Pydantic models |
| `Field()` | Defines additional field constraints |
| `model_validate()` | Validates input and creates a model instance |
| `ValidationError` | Provides information about validation failures |
| `ge` | Greater than or equal to |
| `le` | Less than or equal to |
| `gt` | Greater than |
| `min_length` | Minimum string length |
| Type coercion | Converts compatible input values to expected types |

---

## Practice Challenges

After completing the exercises, try these additional challenges:

1. Change customer age to 17. Observe the validation error.
2. Enter age as `"thirty"`. Observe the type validation error.
3. Enter a policy number with fewer than five characters.
4. Set premium to zero.
5. Set premium to a negative value.
6. Enter age as `"28"` and check the resulting Python data type.

Try changing the values yourself and observe how Pydantic responds.

---

## Important Learning Takeaway

Python type hints help communicate expected data types, but they do not enforce runtime validation on their own.

Pydantic provides a structured way to validate incoming data using Python type annotations and validation rules.

**Never assume incoming data is correct. Validate it before relying on it.**

---

## YouTube Video

Watch the corresponding Lesson 01 video on the **A Model to Mission** YouTube channel.

**Video:** Pydantic Explained: Why Python Needs Data Validation | Beginner's Guide

YouTube Link: [Add your published video URL here]

---

## What's Next?

**Lesson 02 – Pydantic BaseModel: Build Your First Data Model**

In the next lesson, we will explore `BaseModel` in greater detail, create structured models, and understand how Pydantic validates data.

---

## About A Model to Mission

**Understand AI. Build What Matters.**

This learning series is designed to help developers build practical Python, Pydantic, PydanticAI, and AI Engineering skills through clear explanations, hands-on coding, and real-world projects.

Learn step by step. Build with confidence. Apply what matters.