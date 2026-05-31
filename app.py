import streamlit as st
import pandas as pd
import re
from datetime import date, datetime
from database import (
    add_patient,
    get_patients,
    get_patient_by_id,
    update_patient,
    delete_patient
)
from predictor import predict_health

# ─────────────────────────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="MIRA Health Prediction",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 MIRA Health Prediction System")

# ─────────────────────────────────────────────────────────────
# Helper Function
# ─────────────────────────────────────────────────────────────
def valid_email(email):
    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    return bool(re.match(pattern, email))


# ─────────────────────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────────────────────
with st.sidebar:

    st.header("Navigation")

    menu = st.radio(
        "Select Option",
        [
            "Dashboard",
            "Add Patient",
            "Search Patient",
            "Edit Patient",
            "Delete Patient"
        ]
    )

    st.divider()

    st.write(f"Total Records: {len(get_patients())}")


# ─────────────────────────────────────────────────────────────
# Dashboard
# ─────────────────────────────────────────────────────────────
if menu == "Dashboard":

    st.header("Patient Records")

    patients = get_patients()

    if not patients:
        st.info("No patient records found.")

    else:

        glucose_avg = sum(p[4] for p in patients) / len(patients)
        haemoglobin_avg = sum(p[5] for p in patients) / len(patients)
        cholesterol_avg = sum(p[6] for p in patients) / len(patients)

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Patients", len(patients))

        with col2:
            st.metric("Average Glucose", f"{glucose_avg:.1f}")

        with col3:
            st.metric("Average Haemoglobin", f"{haemoglobin_avg:.1f}")

        with col4:
            st.metric("Average Cholesterol", f"{cholesterol_avg:.1f}")

        st.divider()

        df = pd.DataFrame(
            patients,
            columns=[
                "ID",
                "Full Name",
                "DOB",
                "Email",
                "Glucose",
                "Haemoglobin",
                "Cholesterol",
                "AI Remarks"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )


# ─────────────────────────────────────────────────────────────
# Add Patient
# ─────────────────────────────────────────────────────────────
elif menu == "Add Patient":

    st.header("Add New Patient")

    with st.form("add_patient_form"):

        col1, col2 = st.columns(2)

        with col1:
            full_name = st.text_input("Full Name")

        with col2:
            dob = st.date_input(
                "Date of Birth",
                min_value=date(1900, 1, 1),
                max_value=date.today()
            )

        email = st.text_input("Email Address")

        st.subheader("Blood Test Results")

        col3, col4, col5 = st.columns(3)

        with col3:
            glucose = st.number_input("Glucose", min_value=0.0)

        with col4:
            haemoglobin = st.number_input("Haemoglobin", min_value=0.0)

        with col5:
            cholesterol = st.number_input("Cholesterol", min_value=0.0)

        submit = st.form_submit_button("Predict & Save")

    if submit:

        errors = []

        if not full_name.strip():
            errors.append("Full Name is required.")

        if not valid_email(email):
            errors.append("Enter a valid email address.")

        if glucose <= 0:
            errors.append("Glucose must be greater than 0.")

        if haemoglobin <= 0:
            errors.append("Haemoglobin must be greater than 0.")

        if cholesterol <= 0:
            errors.append("Cholesterol must be greater than 0.")

        if errors:
            for error in errors:
                st.error(error)

        else:

            with st.spinner("Generating AI health assessment..."):
                remarks = predict_health(
                    glucose,
                    haemoglobin,
                    cholesterol
                )

            add_patient((
                full_name,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            ))

            st.success("Patient added successfully.")

            st.subheader("AI Health Assessment")
            st.info(remarks)


# ─────────────────────────────────────────────────────────────
# Search Patient
# ─────────────────────────────────────────────────────────────
elif menu == "Search Patient":

    st.header("Search Patient")

    search_query = st.text_input("Search by Name or Email", placeholder="e.g. John or john@example.com")

    if search_query.strip():

        patients = get_patients()

        results = [
            p for p in patients
            if search_query.lower() in p[1].lower()
            or search_query.lower() in p[3].lower()
        ]

        if results:

            st.success(f"{len(results)} record(s) found.")

            df = pd.DataFrame(
                results,
                columns=[
                    "ID",
                    "Full Name",
                    "DOB",
                    "Email",
                    "Glucose",
                    "Haemoglobin",
                    "Cholesterol",
                    "AI Remarks"
                ]
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.warning("No records found matching your search.")

    else:
        st.info("Enter a name or email address to search.")


# ─────────────────────────────────────────────────────────────
# Edit Patient
# ─────────────────────────────────────────────────────────────
elif menu == "Edit Patient":

    st.header("Edit Patient Record")

    patients = get_patients()

    if not patients:
        st.info("No patients available.")

    else:

        patient_options = {
            f"{p[0]} - {p[1]}": p[0]
            for p in patients
        }

        selected = st.selectbox(
            "Select Patient",
            list(patient_options.keys())
        )

        patient_id = patient_options[selected]

        patient = get_patient_by_id(patient_id)

        if patient:

            with st.form("edit_form"):

                col1, col2 = st.columns(2)

                with col1:
                    full_name = st.text_input(
                        "Full Name",
                        value=patient[1]
                    )

                with col2:
                    dob = st.date_input(
                        "Date of Birth",
                        value=datetime.strptime(
                            patient[2],
                            "%Y-%m-%d"
                        ).date(),
                        min_value=date(1900, 1, 1),
                        max_value=date.today()
                    )

                email = st.text_input(
                    "Email Address",
                    value=patient[3]
                )

                st.subheader("Blood Test Results")

                col3, col4, col5 = st.columns(3)

                with col3:
                    glucose = st.number_input(
                        "Glucose",
                        value=float(patient[4]),
                        min_value=0.0
                    )

                with col4:
                    haemoglobin = st.number_input(
                        "Haemoglobin",
                        value=float(patient[5]),
                        min_value=0.0
                    )

                with col5:
                    cholesterol = st.number_input(
                        "Cholesterol",
                        value=float(patient[6]),
                        min_value=0.0
                    )

                regenerate = st.checkbox("Re-generate AI Assessment")

                submit = st.form_submit_button("Save Changes")

            if submit:

                errors = []

                if not full_name.strip():
                    errors.append("Full Name is required.")

                if not valid_email(email):
                    errors.append("Enter a valid email address.")

                if errors:
                    for error in errors:
                        st.error(error)

                else:

                    remarks = patient[7]

                    if regenerate:
                        with st.spinner("Re-generating AI health assessment..."):
                            remarks = predict_health(
                                glucose,
                                haemoglobin,
                                cholesterol
                            )

                    update_patient(
                        patient_id,
                        (
                            full_name,
                            str(dob),
                            email,
                            glucose,
                            haemoglobin,
                            cholesterol,
                            remarks
                        )
                    )

                    st.success("Patient updated successfully.")

                    st.subheader("Updated AI Assessment")
                    st.info(remarks)


# ─────────────────────────────────────────────────────────────
# Delete Patient
# ─────────────────────────────────────────────────────────────
elif menu == "Delete Patient":

    st.header("Delete Patient Record")

    patients = get_patients()

    if not patients:
        st.info("No patients available.")

    else:

        patient_options = {
            f"{p[0]} - {p[1]}": p[0]
            for p in patients
        }

        selected = st.selectbox(
            "Select Patient",
            list(patient_options.keys())
        )

        patient_id = patient_options[selected]

        patient = get_patient_by_id(patient_id)

        if patient:

            st.subheader("Patient Summary")

            st.write(f"Name: {patient[1]}")
            st.write(f"Email: {patient[3]}")
            st.write(f"DOB: {patient[2]}")
            st.write(f"Glucose: {patient[4]}")
            st.write(f"Haemoglobin: {patient[5]}")
            st.write(f"Cholesterol: {patient[6]}")

            st.warning("This action cannot be undone.")

            if st.button("Delete Patient"):

                delete_patient(patient_id)

                st.success("Patient deleted successfully.")

                st.rerun()