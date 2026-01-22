from pydantic import BaseModel

# =====================================================
# 1. NESTED MODEL (Address information)
# =====================================================
class Adress(BaseModel):
    # These fields define the structure of an address
    city: str          # City name (must be a string)
    state: str         # State name (string)
    pin_code: int      # Postal / ZIP code (integer)


# =====================================================
# 2. MAIN MODEL (Patient information)
# =====================================================
class patient(BaseModel):
    # Basic patient identity fields
    patient_id: str    # Unique patient identifier
    name: str          # Patient name
    age: int           # Age must be an integer
    email: str         # Email address

    # Physical measurements
    weight_kg: float   # Weight in kilograms
    height_cm: float   # Height in centimeters

    # Personal details
    married: bool      # Marital status (True / False)

    # List of allergies
    # list[str] means: a list containing only strings
    allergies: list[str]

    # Dictionary of contact details
    # key -> string, value -> string
    contact_details: dict[str, str]

    # Nested Pydantic model
    # This tells Pydantic:
    # "adress must follow the Adress schema"
    adress: Adress


# =====================================================
# 3. RAW ADDRESS DATA (Normal Python dict)
# =====================================================
address = {
    "city": "New York",
    "state": "NY",
    "pin_code": 10001
}


# =====================================================
# 4. CREATE Address MODEL INSTANCE
# =====================================================
# **address unpacks the dictionary into keyword arguments
# Equivalent to:
# Adress(city="New York", state="NY", pin_code=10001)
patient_1_address = Adress(**address)


# =====================================================
# 5. RAW PATIENT DATA (Dictionary)
# =====================================================
patient_1 = {
    "patient_id": "P001",
    "name": "Alice",
    "age": 29,
    "email": "chitakin876@gmail.com",
    "weight_kg": 65.0,
    "height_cm": 170.0,
    "married": False,
    "allergies": ["pollen", "nuts"],

    # Dictionary type field
    "contact_details": {
        "phone": "1234567890",
        "address": "123 Main St"
    },

    # Passing a Pydantic model inside another model
    # Pydantic fully supports this
    "adress": patient_1_address
}


# =====================================================
# 6. CREATE Patient MODEL INSTANCE
# =====================================================
# Pydantic will:
# - Validate all fields
# - Validate nested Adress model
# - Convert everything into a Python object
patient_obj = patient(**patient_1)


# =====================================================
# 7. PRINTING THE MODEL
# =====================================================
# Prints the entire validated patient object
print(patient_obj)


# =====================================================
# 8. ACCESSING NESTED DATA
# =====================================================
# Access nested model fields using dot notation
# This works because 'adress' is an Adress object
print(patient_obj.adress.city)
