import os
import numpy as np
from sklearn.ensemble import RandomForestClassifier

# ─────────────────────────────────────────────────────────────
# Train a simple Random Forest model on synthetic health data
# This runs locally — no internet or API key required
# ─────────────────────────────────────────────────────────────

def _build_model():
    """
    Trains a Random Forest classifier on synthetic patient data.
    Features: [glucose, haemoglobin, cholesterol]
    Labels:
        0 = Normal
        1 = Diabetes Risk
        2 = Anaemia Risk
        3 = Cardiovascular Risk
        4 = Multiple Risks
    """
    np.random.seed(42)

    X = []
    y = []

    # Normal (label 0)
    for _ in range(200):
        g  = np.random.uniform(70, 99)
        h  = np.random.uniform(12.0, 17.5)
        c  = np.random.uniform(150, 199)
        X.append([g, h, c])
        y.append(0)

    # Diabetes Risk — high glucose (label 1)
    for _ in range(200):
        g  = np.random.uniform(126, 300)
        h  = np.random.uniform(12.0, 17.5)
        c  = np.random.uniform(150, 239)
        X.append([g, h, c])
        y.append(1)

    # Anaemia Risk — low haemoglobin (label 2)
    for _ in range(200):
        g  = np.random.uniform(70, 99)
        h  = np.random.uniform(5.0, 11.9)
        c  = np.random.uniform(150, 199)
        X.append([g, h, c])
        y.append(2)

    # Cardiovascular Risk — high cholesterol (label 3)
    for _ in range(200):
        g  = np.random.uniform(70, 99)
        h  = np.random.uniform(12.0, 17.5)
        c  = np.random.uniform(240, 400)
        X.append([g, h, c])
        y.append(3)

    # Multiple Risks (label 4)
    for _ in range(200):
        g  = np.random.uniform(126, 300)
        h  = np.random.uniform(5.0, 11.9)
        c  = np.random.uniform(240, 400)
        X.append([g, h, c])
        y.append(4)

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(np.array(X), np.array(y))
    return model


# Train once at import time
_model = _build_model()

_remarks = {
    0: (
        "All blood test values are within normal ranges. "
        "Glucose, haemoglobin, and cholesterol levels indicate no immediate health risks. "
        "Routine monitoring is recommended to maintain current health status."
    ),
    1: (
        "Glucose level is elevated, indicating a potential risk for Type 2 Diabetes or pre-diabetes. "
        "Haemoglobin and cholesterol values are within acceptable ranges. "
        "A fasting glucose retest and consultation with a physician is advised."
    ),
    2: (
        "Haemoglobin level is below the normal threshold, suggesting a possible risk of anaemia. "
        "Glucose and cholesterol values appear normal. "
        "Dietary assessment and further haematological investigation are recommended."
    ),
    3: (
        "Cholesterol level is elevated, indicating an increased cardiovascular risk. "
        "Glucose and haemoglobin values are within normal ranges. "
        "Lifestyle modification and lipid panel follow-up are strongly advised."
    ),
    4: (
        "Multiple abnormal values detected: elevated glucose, low haemoglobin, and high cholesterol. "
        "This combination suggests significant risks for diabetes, anaemia, and cardiovascular disease. "
        "Immediate comprehensive medical evaluation is strongly recommended."
    ),
}


def predict_health(glucose: float, haemoglobin: float, cholesterol: float) -> str:
    """
    Uses a locally trained Random Forest model to predict health risk
    based on glucose, haemoglobin, and cholesterol values.
    """
    features = np.array([[glucose, haemoglobin, cholesterol]])
    label = int(_model.predict(features)[0])
    return _remarks.get(label, "Unable to generate assessment.")