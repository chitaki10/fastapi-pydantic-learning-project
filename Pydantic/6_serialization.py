"""
========================================================
Pydantic v2 – Complete Dump / JSON Dump / Nested Models
Include, Exclude, Exclude Unset, Exclude None
========================================================

This file is meant as a FUTURE REFERENCE.
Read comments carefully – they explain WHY, not just HOW.
"""

from pydantic import BaseModel, Field, computed_field
from typing import Optional, List


# -------------------------------------------------------
# 1. NESTED MODEL
# -------------------------------------------------------
class Address(BaseModel):
    city: str
    pincode: int


# -------------------------------------------------------
# 2. MAIN MODEL
# -------------------------------------------------------
class User(BaseModel):
    # REQUIRED fields (must be provided)
    id: int
    name: str

    # OPTIONAL fields (can be None or omitted)
    email: Optional[str] = None
    age: Optional[int] = None

    # DEFAULT field (value exists even if user does not send it)
    is_active: bool = True

    # NESTED model (dict -> Address object automatically)
    address: Address

    # ---------------------------------------------------
    # COMPUTED FIELD
    # - Not part of input
    # - Calculated from existing fields
    # - Appears in model_dump / API response
    # ---------------------------------------------------
    @computed_field
    @property
    def is_adult(self) -> bool:
        # property: allows access like an attribute (user.is_adult)
        # computed_field: tells Pydantic to include this in output
        return self.age is not None and self.age >= 18


# -------------------------------------------------------
# 3. CREATE MODEL INSTANCE
# -------------------------------------------------------
user = User(
    id=1,
    name="Charan",
    age=22,
    address={
        "city": "Hyderabad",
        "pincode": 500001
    }
)

# -------------------------------------------------------
# 4. BASIC model_dump() -> Python dict
# -------------------------------------------------------
# Includes everything (including None values)
print("\n--- FULL DUMP ---")
print(user.model_dump())


# -------------------------------------------------------
# 5. exclude_unset=True
# -------------------------------------------------------
# Removes fields NOT explicitly provided by user
# (defaults like is_active are removed)
print("\n--- EXCLUDE UNSET ---")
print(user.model_dump(exclude_unset=True))


# -------------------------------------------------------
# 6. exclude_none=True
# -------------------------------------------------------
# Removes fields whose value is None
print("\n--- EXCLUDE NONE ---")
print(user.model_dump(exclude_none=True))


# -------------------------------------------------------
# 7. include={...}
# -------------------------------------------------------
# Only include selected fields
print("\n--- INCLUDE SELECTED FIELDS ---")
print(
    user.model_dump(
        include={"id", "name", "is_adult"}
    )
)


# -------------------------------------------------------
# 8. exclude={...}
# -------------------------------------------------------
# Remove specific fields from output
print("\n--- EXCLUDE SELECTED FIELDS ---")
print(
    user.model_dump(
        exclude={"email", "age"}
    )
)


# -------------------------------------------------------
# 9. NESTED INCLUDE / EXCLUDE
# -------------------------------------------------------
# Include only city from address
print("\n--- NESTED INCLUDE ---")
print(
    user.model_dump(
        include={"address": {"city"}}
    )
)


# -------------------------------------------------------
# 10. model_dump_json() -> JSON STRING
# -------------------------------------------------------
print("\n--- JSON DUMP ---")
print(user.model_dump_json())


# -------------------------------------------------------
# 11. JSON DUMP with OPTIONS
# -------------------------------------------------------
print("\n--- PRETTY JSON (CLEAN API RESPONSE) ---")
print(
    user.model_dump_json(
        indent=2,              # Pretty formatting
        exclude_none=True,     # Remove None fields
        exclude_unset=True     # Remove default-only fields
    )
)

"""
========================================================
MENTAL SUMMARY
========================================================

model_dump()        -> Python dict
model_dump_json()   -> JSON string

exclude_unset       -> Field NOT provided by user
exclude_none        -> Field value is None
include             -> Only these fields
exclude             -> Remove these fields

computed_field:
- Derived value
- Read-only
- Appears in output
- Cannot be user input

nested models:
- Dicts automatically become objects
- Validation is recursive

Golden rule:
Internal logic -> full model
External output -> controlled dump
========================================================
"""
