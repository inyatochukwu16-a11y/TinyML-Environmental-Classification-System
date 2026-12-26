import joblib
from pathlib import Path

MODEL_PATH = Path("models/ldr_classifier.pkl")

OUTPUT_PATH = Path(
    "firmware/esp32/environmental_classifier/model_parameters.h"
)

model = joblib.load(MODEL_PATH)
tree = model.tree_

# Confirm this is the expected single-split decision tree.
if tree.node_count != 3:
    raise ValueError("Expected a three-node Decision Tree.")

if tree.feature[0] != 0:
    raise ValueError("Expected Light_ADC as the splitting feature.")

if tree.children_left[0] != 1 or tree.children_right[0] != 2:
    raise ValueError("Unexpected tree structure.")

threshold = int(tree.threshold[0])

left_class = model.classes_[tree.value[1].argmax()]
right_class = model.classes_[tree.value[2].argmax()]

if left_class != "LOW_LIGHT" or right_class != "BASELINE":
    raise ValueError("Unexpected class mapping.")

header = f"""#pragma once

// Automatically generated from models/ldr_classifier.pkl
// Do not edit manually.

constexpr int LIGHT_THRESHOLD = {threshold};

constexpr const char* LOW_LIGHT_LABEL = "{left_class}";
constexpr const char* BASELINE_LABEL = "{right_class}";
"""

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_PATH.write_text(header, encoding="utf-8")

print("MODEL EXPORT SUCCESSFUL")
print("-----------------------")
print(f"Threshold: {threshold}")
print(f"Left branch: {left_class}")
print(f"Right branch: {right_class}")
print(f"Generated: {OUTPUT_PATH}")