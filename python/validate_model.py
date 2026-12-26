
import pandas as pd
import joblib
import os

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

# Calculate evaluation metrics
accuracy = accuracy_score(y, predictions)
report = classification_report(y, predictions)
matrix = confusion_matrix(y, predictions)

# Identify incorrect predictions
results = df.copy()
results["Predicted_Label"] = predictions

errors = results[
    results["Label"] != results["Predicted_Label"]
]

# Build validation report
output = []

output.append("INDEPENDENT VALIDATION RESULTS")
output.append("==============================")
output.append(f"Total readings: {len(df)}")

output.append("\nAccuracy:")
output.append(f"{accuracy * 100:.2f}%")

output.append("\nClassification Report:")
output.append(report)

output.append("Confusion Matrix:")
output.append(str(matrix))

output.append("\nINCORRECT PREDICTIONS:")
output.append(
    errors[["Light_ADC", "Label", "Predicted_Label"]].to_string(index=False)
    if not errors.empty
    else "No incorrect predictions."
)

output.append("\nValidation complete.")

# Combine report
report_text = "\n".join(output)

# Display results
print(report_text)

# Save report
os.makedirs("reports", exist_ok=True)

with open(
    "reports/independent_validation_report.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(report_text)

print("\nReport saved successfully:")
print("reports/independent_validation_report.txt")
