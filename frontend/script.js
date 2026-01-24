const API = "http://127.0.0.1:8000";

function toggleSection(id) {
  document.querySelectorAll("section").forEach(sec => sec.classList.add("hidden"));
  document.getElementById(id).classList.remove("hidden");
}

// CREATE
async function createPatient() {
  const patient = {
    patient_id: c_id.value,
    name: c_name.value,
    age: Number(c_age.value),
    email: c_email.value,
    height_cm: Number(c_height.value),
    weight_kg: Number(c_weight.value)
  };

  const res = await fetch(`${API}/create`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(patient)
  });

  alert((await res.json()).message);
}

// VIEW
async function loadPatients() {
  const res = await fetch(`${API}/view`);
  const data = await res.json();
  output.textContent = JSON.stringify(data, null, 2);
}

// UPDATE
async function updatePatient() {
  const updates = {};
  if (u_name.value) updates.name = u_name.value;
  if (u_age.value) updates.age = Number(u_age.value);
  if (u_height.value) updates.height_cm = Number(u_height.value);
  if (u_weight.value) updates.weight_kg = Number(u_weight.value);

  const res = await fetch(`${API}/edit/${u_id.value}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(updates)
  });

  alert((await res.json()).message);
}

// DELETE
async function deletePatient() {
  const res = await fetch(`${API}/delete/${d_id.value}`, {
    method: "DELETE"
  });

  alert((await res.json()).message);
}
