#def insert_into_datavase(name,age):
##   print(age)

#insert_into_datavase("John",'30')

## here age is string but we want it to be integer so we can do this by normal way by type casting

#def insert_into_database(name: str, age: int):
 #   print(age)
#insert_into_database("John", '30')

## here when we do type casting the age is still string an d its not giving any error 



# so we do it by using if statement


#def insert_into_database(name: str, age):
    #if not isinstance(age, int):
       # raise ValueError("Age must be an integer")
   # print(age)
#insert_into_database("John", '30')

#output:


###base) PS C:\Users\chita\OneDrive\Desktop\FASTAPI\Pydantic> python 1_pydantic_why.py
#Traceback (most recent call last):
 # File "C:\Users\chita\OneDrive\Desktop\FASTAPI\Pydantic\1_pydantic_why.py", line 17, in <module>
   # insert_into_database("John", '30')
 # File "C:\Users\chita\OneDrive\Desktop\FASTAPI\Pydantic\1_pydantic_why.py", line 15, in insert_into_database
   # raise ValueError("Age must be an integer")
#ValueError: Age must be an integer
#(base) PS C:\Users\chita\OneDrive\Desktop\FASTAPI\Pydantic> 



## this is the right way but not the efficient way so we use pydantic
from pydantic import BaseModel
class Patient(BaseModel):
    name: str
    age: int
def insert_into_database(patient: Patient):
    print(patient.name)
    print(patient.age)

patient_info = {
    "name": "John",
    "age": "30" # age is string but pydantic will convert it to integer
}

insert_into_database(Patient(**patient_info))