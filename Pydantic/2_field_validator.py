from pydantic import BaseModel, EmailStr, field_validator
from typing import List, Dict


# =====================================================
# 1. PATIENT MODEL (Pydantic Schema)
# =====================================================
class Patient(BaseModel):
    # -------------------------------
    # Basic patient information
    # -------------------------------
    name: str                # Patient name (string)
    age: int                 # Patient age (integer)

    # EmailStr:
    # - Built-in Pydantic type
    # - Automatically validates email format (contains @, domain, etc.)
    email: EmailStr

    # Physical measurement
    weight_kg: float         # Weight in kilograms

    # Personal details
    married: bool            # True / False

    # List of allergies
    # List[str] ensures all items are strings
    allergies: List[str]

    # Contact details as key-value pairs
    # Dict[str, str] means both keys and values must be strings
    contact_details: Dict[str, str]

    # =================================================
    # 2. FIELD VALIDATOR (Single-field validation)
    # =================================================
    @field_validator('email')
    # field_validator('email'):
    # - This validator runs ONLY for the 'email' field
    # - It runs AFTER EmailStr has already validated the format

    @classmethod
    # @classmethod:
    # - cls refers to the Patient class
    # - value is the already-validated email value
    def validate_email(cls, value):
        """
        Business rule:
        Only allow emails from approved hospital domains
        """

        # Allowed email domains
        valid_domains = ('hdfc.com', 'apollo.com', 'fortis.com')

        # endswith(valid_domains):
        # - Checks if email domain matches any approved domain
        # - Tuple allows checking multiple domains at once
        if not value.endswith(valid_domains):
            raise ValueError(
                "Email must be from an approved hospital domain"
            )

        # IMPORTANT:
        # Always return the value if validation passes
        return value


# =====================================================
# 3. DATABASE INSERT FUNCTION
# =====================================================
def insert_into_database(patient: Patient):
    """
    At this point:
    - Email format is valid
    - Email domain is validated
    - All fields are type-safe
    - No further checks required
    """

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.weight_kg)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)


# =====================================================
# 4. RAW INPUT DATA (Dictionary)
# =====================================================
patient_info = {
    "name": "John",
    "age": 30,
    "email": "john@apollo.com",   # ✅ allowed domain
    "weight_kg": 70.5,
    "married": True,
    "allergies": ["penicillin", "dust"],
    "contact_details": {
        "phone": "1234567890",
        "address": "123 Main St"
    }
}


# =====================================================
# 5. CREATE MODEL + INSERT
# =====================================================
# Patient(**patient_info):
# - Converts dict → Patient object
# - Validates email format (EmailStr)
# - Validates email domain (field_validator)
# - Raises error automatically if validation fails
insert_into_database(Patient(**patient_info))
