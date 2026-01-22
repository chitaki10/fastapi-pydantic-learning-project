from pydantic import BaseModel, EmailStr, model_validator, computed_field
from typing import List, Dict


# =====================================================
# 1. PATIENT MODEL (Pydantic Schema)
# =====================================================
class Patient(BaseModel):
    # -------------------------------
    # Basic information
    # -------------------------------
    name: str                # Patient name
    age: int                 # Patient age

    # EmailStr validates proper email format
    email: EmailStr

    # Physical measurements
    weight_kg: float         # Weight in kilograms
    height_mtr: float        # Height in meters

    # Personal details
    married: bool

    # List of allergies (strings only)
    allergies: List[str]

    # Contact details stored as key-value pairs
    contact_details: Dict[str, str]

    # =================================================
    # 2. MODEL VALIDATOR (Cross-field validation)
    # =================================================
    @model_validator(mode="after")
    def validate_emergency_contacts(self):
        """
        This validator runs AFTER:
        - Type coercion
        - Field validation
        - Model construction

        Use case:
        - Validation logic that depends on MULTIPLE fields
        """

        # Business rule:
        # Patients older than 60 MUST have an emergency contact
        if self.age > 60 and "emeregency" not in self.contact_details:
            raise ValueError(
                "Patients older than 60 must have an emergency contact"
            )

        # IMPORTANT:
        # Always return self in mode="after"
        return self

    # =================================================
    # 3. COMPUTED FIELD (Derived value)
    # =================================================
    @computed_field
    @property
    def bmi_calculator(self) -> float:
        """
        BMI Formula:
        BMI = weight_kg / (height_mtr ** 2)

        - Not provided by user
        - Calculated dynamically
        - Included in model_dump / API response
        """
        return round(self.weight_kg / (self.height_mtr ** 2), 2)


# =====================================================
# 4. DATABASE INSERT FUNCTION
# =====================================================
def insert_into_database(patient: Patient):
    """
    At this point:
    - patient is fully validated
    - model_validator rules are enforced
    - email format is correct
    - BMI is computed safely
    """

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.weight_kg)

    # Computed field accessed like an attribute
    print("BMI", patient.bmi_calculator)

    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)


# =====================================================
# 5. RAW INPUT DATA (Dictionary)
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
        "emeregency": "0987654321",   # required because age > 60
        "address": "123 Main St"
    }
}


# =====================================================
# 6. CREATE MODEL + INSERT
# =====================================================
# Patient(**patient_info):
# - Converts dict → Patient object
# - Runs field validation
# - Runs model_validator
# - Raises error if rules fail
insert_into_database(Patient(**patient_info))
