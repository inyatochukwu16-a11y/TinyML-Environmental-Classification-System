
import pandas as pd
import joblib
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Load independent validation dataset
df = pd.read_csv("dataset/validation_data.csv")

# Load trained LDR-only model
model = joblib.load("models/ldr_classifier.pkl")

# Prepare features and actual labels
X = df[["Light_ADC"]]
y = df["Label"]

# Generate predictions
predictions = model.predict(X)

# Evaluation
print("\nINDEPENDENT VALIDATION RESULTS")
print("==============================")

print("Total readings:", len(df))

print("\nAccuracy:")
print(f"{accuracy_score(y, predictions) * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(y, predictions))

print("Confusion Matrix:")
print(confusion_matrix(y, predictions))

# Show incorrect predictions
results = df.copy()
results["Predicted_Label"] = predictions

errors = results[
    results["Label"] != results["Predicted_Label"]
]

print("\nINCORRECT PREDICTIONS:")
print(errors[["Light_ADC", "Label", "Predicted_Label"]])

print("\nValidation complete.")
