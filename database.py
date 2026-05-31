import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "patients.db")

conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    dob TEXT NOT NULL,
    email TEXT NOT NULL,
    glucose REAL NOT NULL,
    haemoglobin REAL NOT NULL,
    cholesterol REAL NOT NULL,
    remarks TEXT
)
""")
conn.commit()


def add_patient(data):
    cursor.execute("""
    INSERT INTO patients
    (full_name, dob, email, glucose, haemoglobin, cholesterol, remarks)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, data)
    conn.commit()
    return cursor.lastrowid


def get_patients():
    cursor.execute("SELECT * FROM patients ORDER BY id DESC")
    return cursor.fetchall()


def get_patient_by_id(patient_id):
    cursor.execute("SELECT * FROM patients WHERE id=?", (patient_id,))
    return cursor.fetchone()


def update_patient(patient_id, data):
    cursor.execute("""
    UPDATE patients
    SET full_name=?, dob=?, email=?, glucose=?, haemoglobin=?, cholesterol=?, remarks=?
    WHERE id=?
    """, (*data, patient_id))
    conn.commit()


def delete_patient(patient_id):
    cursor.execute("DELETE FROM patients WHERE id=?", (patient_id,))
    conn.commit()