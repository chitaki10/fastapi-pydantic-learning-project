from fastapi import FastAPI,Path,HTTPException,Query 
from fastapi.responses import JSONResponse
import json 
from pydantic import BaseModel, Field , field_validator,computed_field,model_validator,Field
from typing import List,Dict,Optional,Annotated,Literal

app = FastAPI()
class Patient(BaseModel):
    patient_id: Annotated[str, Field(...,description="ID of the patients",examples=["P001"])]
    name: Annotated[str,Field(...,description = "Name of the patient",example = "John Doe")]
    age: Annotated[int,Field(...,gt = 0, lt =120,description = "Age of thee patient",example = 30)]
    email: Annotated[Optional[str],Field(None,description = "Email of the patient",example = "abc@gmail.com")]
    weight_kg: Annotated[float,Field(...,gt =0,lt = 160,description = "Weight in kgs",example = 70.5)]
    height_cm: Annotated[float,Field(...,gt =0,lt = 250,description = "Height in cms",example = 175.0)]
class PatientUpdate(BaseModel):
    name: Annotated[Optional[str],Field(default=None)]
    city: Annotated[Optional[str],Field(default=None)]
    age: Annotated[Optional[int],Field(default=None,gt = 0, lt =120)]
    gender: Annotated[Optional[str],Literal['male','female'],Field(default=None)]
    height_cm: Annotated[Optional[float],Field(default=None,gt =0,lt = 250)]
    weight_kg: Annotated[Optional[float],Field(default=None,gt =0,lt = 160)]

    @computed_field
    @property
    def bmi(self) -> float:
        height_mtr = self.height_cm / 100
        bmi = round(self.weight_kg / (height_mtr ** 2), 2)
        return bmi
    @computed_field
    @property
    def verdict(self)-> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 24.9:
            return "Normal weight"
        elif 25 <= self.bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity"
def load_data():
    with open("patients.json", "r") as file:
        data = json.load(file)
    return data 
def save_data(data):
        with open('patients.json', 'w') as file:
            json.dump(data, file, indent=4)

@app.get("/")
def read_root():
    return {"patient_management_system": "Welcome"}

@app.get("/view")
def get_patients():
    data = load_data()
    return data

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str =Path(...,description = 'id of the patient',example= 'P005')):  # ← Fixed: Added parameter
    data = load_data()
    
    # Since data is a LIST, we need to search through it
    for patient in data:
        if patient["patient_id"] == patient_id:
            return patient
    
        raise HTTPException(status_code = 404,detail = "patient not found IN YOUR RECORDS ")
@app.get('/sort')
def sort_patients(
    sort_by: str = Query(..., description='Sort on the basis of height, weight or bmi'), 
    order: str = Query('asc', description='sort in asc or desc order')
):
    valid_fields = ['height_cm', 'weight_kg', 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid field: select from {valid_fields}')
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail='Invalid order: select between asc and desc')
    
    data = load_data()  # This returns a LIST, not a dict
    
    sort_order = True if order == 'desc' else False
    
    # Remove .values() since data is already a list
    sorted_data = sorted(data, key=lambda x: x.get(sort_by, 0), reverse=sort_order)
    
    return sorted_data

@app.post("/create")
def create_patient(patient: Patient):
    data = load_data()

    # Check if patient already exists
    if any(p["patient_id"] == patient.patient_id for p in data):
        raise HTTPException(status_code=400, detail="Patient ID already exists")

    # Save full patient including computed fields
    data.append(patient.model_dump())

    save_data(data)

    return JSONResponse(
        content={"message": "Patient created successfully"},
        status_code=201
    )
@app.put("/edit/{patient_id}")
def update_patient(patient_id :str ,patient_update: PatientUpdate):
    data = load_data()
    




if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)  # ← Fixed
