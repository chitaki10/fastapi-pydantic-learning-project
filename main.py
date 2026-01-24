from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

import json
from pydantic import BaseModel, Field, computed_field
from typing import Optional, Annotated, Literal


# =====================================================
# FASTAPI APP WITH CUSTOM SWAGGER UI
# =====================================================
app = FastAPI(
    title="Patient Management System",
    swagger_ui_parameters={
        "customCssUrl": "/static/swagger.css",
        "docExpansion": "none",
        "defaultModelsExpandDepth": -1,
    }
)

# =====================================================
# CORS (Frontend → Backend)
# =====================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # DEV only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================================
# STATIC FILES (Frontend + Swagger CSS)
# =====================================================
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")
app.mount("/static", StaticFiles(directory="static"), name="static")


# =====================================================
# PATIENT MODEL
# =====================================================
class Patient(BaseModel):
    patient_id: Annotated[str, Field(..., example="P001")]
    name: Annotated[str, Field(..., example="John Doe")]
    age: Annotated[int, Field(..., gt=0, lt=120)]
    email: Optional[str] = None
    weight_kg: Annotated[float, Field(..., gt=0, lt=160)]
    height_cm: Annotated[float, Field(..., gt=0, lt=250)]

    @computed_field
    @property
    def bmi(self) -> float:
        height_m = self.height_cm / 100
        return round(self.weight_kg / (height_m ** 2), 2)

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif self.bmi < 25:
            return "Normal weight"
        elif self.bmi < 30:
            return "Overweight"
        return "Obesity"


# =====================================================
# UPDATE MODEL (PARTIAL)
# =====================================================
class PatientUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = Field(default=None, gt=0, lt=120)
    gender: Optional[Literal["male", "female"]] = None
    height_cm: Optional[float] = Field(default=None, gt=0, lt=250)
    weight_kg: Optional[float] = Field(default=None, gt=0, lt=160)


# =====================================================
# FILE HANDLING
# =====================================================
def load_data():
    try:
        with open("patients.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_data(data):
    with open("patients.json", "w") as f:
        json.dump(data, f, indent=4)


# =====================================================
# ROUTES
# =====================================================

# Serve frontend on root
@app.get("/")
def serve_frontend():
    return FileResponse("frontend/index.html")


@app.get("/view")
def view_patients():
    return load_data()


@app.get("/patient/{patient_id}")
def get_patient(patient_id: str):
    for patient in load_data():
        if patient["patient_id"] == patient_id:
            return patient
    raise HTTPException(status_code=404, detail="Patient not found")


@app.get("/sort")
def sort_patients(sort_by: str, order: str = "asc"):
    valid_fields = {"height_cm", "weight_kg", "bmi"}
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail="Invalid sort field")

    data = load_data()
    return sorted(
        data,
        key=lambda x: x.get(sort_by, 0),
        reverse=(order == "desc"),
    )


@app.post("/create")
def create_patient(patient: Patient):
    data = load_data()
    if any(p["patient_id"] == patient.patient_id for p in data):
        raise HTTPException(status_code=400, detail="Patient ID already exists")

    data.append(patient.model_dump())
    save_data(data)
    return {"message": "Patient created successfully"}


@app.put("/edit/{patient_id}")
def update_patient(patient_id: str, patient_update: PatientUpdate):
    data = load_data()
    for index, patient in enumerate(data):
        if patient["patient_id"] == patient_id:
            patient.update(patient_update.model_dump(exclude_unset=True))
            data[index] = Patient(**patient).model_dump()
            save_data(data)
            return {"message": "Patient updated successfully"}

    raise HTTPException(status_code=404, detail="Patient not found")


@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):
    data = load_data()
    for index, patient in enumerate(data):
        if patient["patient_id"] == patient_id:
            data.pop(index)
            save_data(data)
            return {"message": "Patient deleted successfully"}

    raise HTTPException(status_code=404, detail="Patient not found")
