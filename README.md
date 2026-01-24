<img width="881" height="762" alt="image" src="https://github.com/user-attachments/assets/041517b8-29c3-4634-9067-990650f14851" /># 🏥 Patient Management System (FastAPI Learning Project)

A simple **full-stack Patient Management System** built while **learning FastAPI and Pydantic**.  
This project focuses on understanding **REST APIs, data validation, CRUD operations**, and how to connect a backend with a lightweight frontend.

> ⚠️ This is a **learning project**, not a production system.

---

## 🚀 What I Learned from This Project

- FastAPI fundamentals (routing, request/response lifecycle)
- Pydantic models and validation
- Computed fields (BMI & health verdict)
- CRUD operations (Create, Read, Update, Delete)
- File-based storage using JSON
- Serving frontend files with FastAPI
- Connecting frontend (HTML/CSS/JS) with backend APIs
- Custom Swagger UI theming
- CORS handling

---

## ✨ Features

- ➕ Create patient records  
- 📋 View all patients  
- ✏️ Update selected patient fields  
- 🗑️ Delete patient records  
- 📊 Automatic BMI calculation & health verdict  
- 🎨 Interactive and colorful UI  
- 📚 Auto-generated API docs using Swagger  

---

## 🖥️ UI Preview

### ➕ Create Patient
<img width="868" height="852" alt="image" src="https://github.com/user-attachments/assets/acd5a2ea-fb05-4dd8-815d-094ba2bd0fb3" />


### 📋 View Patients
<img width="881" height="762" alt="image" src="https://github.com/user-attachments/assets/446dff6f-e50f-440b-97a8-b0e1ef686bd6" />


### ✏️ Update Patient
<img width="864" height="823" alt="image" src="https://github.com/user-attachments/assets/1b4b43d6-c0fc-47a6-a3d1-1eff2e932fbc" />


### 🗑️ Delete Patient
<img width="817" height="720" alt="image" src="https://github.com/user-attachments/assets/fef57511-7575-4e39-a365-3c4de0da52f5" />


---

## 🛠️ Tech Stack

- **Backend**: FastAPI, Pydantic (v2)
- **Frontend**: HTML, CSS, Vanilla JavaScript
- **Storage**: JSON file (for learning purposes)
- **API Docs**: Swagger UI (custom themed)

---

## ▶️ How to Run Locally

git clone https://github.com/YOUR_USERNAME/fastapi-patient-management.git
cd fastapi-patient-management
python -m venv fastapi
fastapi\Scripts\activate   # Windows
pip install fastapi uvicorn pydantic
uvicorn main:app --reload
```bash
