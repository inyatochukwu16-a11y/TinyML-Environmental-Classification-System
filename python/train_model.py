import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
import joblib
import os

# Load cleaned dataset
df = pd.read_csv("dataset/environmental_data_clean.csv")

# Features and target
X = df[["Temperature_C", "Humidity_Percent", "Light_ADC"]]
y = df["Label"]

# Create training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Train three-feature model
model = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("\nTHREE-FEATURE MODEL")
print("-------------------")
print("Accuracy:", round(accuracy_score(y_test, predictions) * 100, 2), "%")
print(classification_report(y_test, predictions))
print("Confusion Matrix:")
print(confusion_matrix(y_test, predictions))

print("\nTHREE-FEATURE TREE RULES")
print(export_text(model, feature_names=list(X.columns)))

# Train LDR-only comparison
X_ldr = df[["Light_ADC"]]

X_train_ldr, X_test_ldr, y_train_ldr, y_test_ldr = train_test_split(
    X_ldr,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

ldr_model = DecisionTreeClassifier(
    max_depth=3,
    random_state=42
)

ldr_model.fit(X_train_ldr, y_train_ldr)

ldr_predictions = ldr_model.predict(X_test_ldr)

print("\nLDR-ONLY MODEL")
print("--------------")
print("Accuracy:", round(accuracy_score(y_test_ldr, ldr_predictions) * 100, 2), "%")
print(classification_report(y_test_ldr, ldr_predictions))
print("Confusion Matrix:")
print(confusion_matrix(y_test_ldr, ldr_predictions))

print("\nLDR-ONLY TREE RULES")
print(export_text(ldr_model, feature_names=["Light_ADC"]))

# Save models
os.makedirs("models", exist_ok=True)

joblib.dump(model, "models/environmental_classifier.pkl")
joblib.dump(ldr_model, "models/ldr_classifier.pkl")

print("\nModels saved successfully.")