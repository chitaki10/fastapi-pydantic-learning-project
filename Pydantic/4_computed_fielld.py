from pydantic import BaseModel, EmailStr, model_validator, computed_field
from typing import List, Dict


# =====================================================
# 1. PATIENT MODEL (Pydantic Schema)
# =====================================================
class Patient(BaseModel):
    # -------------------------------
    # Basic patient information
    # -------------------------------
    name: str                # Patient name (string)
    age: int                 # Age must be an integer

    # EmailStr is a special Pydantic type
    # It validates that the value is a proper email format
    email: EmailStr

    # Physical measurements
    weight_kg: float         # Weight in kilograms
    height_mtr: float        # Height in meters

    # Personal details
    married: bool            # Boolean value (True / False)

    # List of allergies
    # List[str] means: list containing only strings
    allergies: List[str]

    # Contact details stored as key-value pairs
    # Dict[str, str] means: both key and value must be strings
    contact_details: Dict[str, str]

    # =================================================
    # 2. COMPUTED FIELD (Derived Value)
    # =================================================
    @computed_field
    # @computed_field:
    # - Tells Pydantic to include this field in output
    # - This field is NOT provided by the user
    # - It is calculated dynamically

    @property
    # @property:
    # - Allows accessing bmi_calculator like an attribute
    #   patient.bmi_calculator
    # - Instead of a function call
    def bmi_calculator(self) -> float:
        # BMI Formula:
        # BMI = weight / (height^2)
        # round(value, 2) -> rounds result to 2 decimal places

        bmi = round((self.weight_kg / self.height_mtr) ** 2, 2)
        return bmi


# =====================================================
# 3. DATABASE INSERT FUNCTION
# =====================================================
def insert_into_database(patient: Patient):
    # patient is already:
    # - Validated
    # - Type-safe
    # - Clean
    # So we can directly trust and use its attributes

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.weight_kg)

    # Computed field accessed like a normal attribute
    print('BMI', patient.bmi_calculator)

    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)


# =====================================================
# 4. RAW INPUT DATA (Dictionary)
# =====================================================
patient_info = {
    "name": "John",
    "age": 67,
    "email": "john@apollo.com",
    "weight_kg": 70.5,
    "married": True,
    "height_mtr": 1.75,
    "allergies": ["penicillin", "dust"],
    "contact_details": {
        "phone": "1234567890",
        "emeregency": "0987654321",
        "address": "123 Main St"
    }
}


# =====================================================
# 5. CREATE MODEL + INSERT INTO DATABASE
# =====================================================
# Patient(**patient_info):
# - Converts dict into Patient object
# - Validates all fields
# - Validates email format
# - Computes BMI when accessed

insert_into_database(Patient(**patient_info))
