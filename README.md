# TinyML Environmental Classification System

An ESP32-based TinyML and Edge AI project that uses environmental sensor data and machine learning to classify lighting conditions locally on a microcontroller.

## Project Overview

This project demonstrates an end-to-end TinyML workflow:

1. Environmental data collection using an ESP32.
2. Dataset preparation and exploratory analysis with Python.
3. Machine learning model training using Scikit-learn.
4. Independent validation using newly collected sensor data.
5. Deployment of the trained classification rule to the ESP32.
6. Real-time, on-device environmental classification.

## Hardware Components

- ESP32 DOIT DevKit V1
- DHT11 temperature and humidity sensor
- Light Dependent Resistor (LDR)
- 1 kΩ resistor
- Breadboard and jumper wires

## Software and Technologies

- Arduino IDE
- C++ / Arduino
- Python
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Joblib
- Git and GitHub

## Machine Learning Model

A Decision Tree classifier was trained using environmental sensor data.

The final deployment uses an LDR-only classifier:

| Light ADC Reading | Classification |
|---|---|
| ≤ 1191 | LOW_LIGHT |
| > 1191 | BASELINE |

The LDR-only model was selected because it achieved the same classification performance as the three-feature model while requiring only one input feature.

## Model Evaluation

### Training/Test Split

- Model: Decision Tree
- Accuracy: 100%
- Evaluation: Stratified random train/test split

### Independent Validation

The model was evaluated using a separate dataset collected after training. The validation dataset was subsequently expanded through additional collection runs using the ESP32 data collector.

| Metric | Result |
|---|---:|
| Total readings | 277 |
| BASELINE correctly classified | 119/119 |
| LOW_LIGHT correctly classified | 158/158 |
| Accuracy | 100% |
| Precision | 100% |
| Recall | 100% |
| F1-score | 100% |
| Incorrect predictions | 0 |

**Confusion Matrix:**

[[119, 0],
 [  0, 158]]


These results demonstrate successful classification across the recorded validation readings under the tested controlled conditions. They do not establish performance across all lighting environments or hardware configurations. Further independent testing is required to assess broader generalisation.
## ESP32 Deployment

The trained classification rule was deployed directly to the ESP32.

- Sensor input: GPIO34
- ADC resolution: 12-bit
- Sampling interval: 2.5 seconds
- Inference: Local ESP32 processing

### Hardware Test Results

| Test Condition | ADC Reading | Prediction | Result |
|---|---:|---|---|
| Normal room lighting | 1683–1697 | BASELINE | PASS |
| Covered LDR | 0 | LOW_LIGHT | PASS |

Classification is performed locally without requiring an internet connection or cloud service.

## Project Structure

```text
TinyML-Environmental-Classification-System/
│
├── firmware/
│   └── esp32/
│       ├── environmental_data_collector/
│       │   └── environmental_data_collector.ino
│       └── environmental_classifier/
│           └── environmental_classifier.ino
│
├── python/
│   ├── data_logger.py
│   ├── explore_dataset.py
│   ├── train_model.py
│   ├── validate_model.py
│   └── visualize_model.py
│
├── dataset/
│   ├── environmental_data.csv
│   ├── environmental_data_clean.csv
│   ├── environmental_data_old_resistor.csv
│   └── validation_data.csv
│
├── models/
│   ├── environmental_classifier.pkl
│   └── ldr_classifier.pkl
│
├── docs/
│   └── model_development.txt
│
├── reports/
│   ├── esp32_deployment_test.md
│   └── independent_validation_report.txt
│
├── plots/
│   ├── decision_tree.png
│   ├── Humidity_Percent_distribution.png
│   ├── Light_ADC_distribution.png
│   └── Temperature_C_distribution.png
│
└── README.md
```

## Engineering Limitations

- The LDR provides raw ADC readings rather than calibrated lux measurements.
- ADC saturation was observed at the lower measurement limit under very dark conditions.
- The DHT11 has limited resolution and response speed.
- Independent validation covered one new collection session per class.
- Broader environmental testing is still required.

## Learning Outcomes

- Embedded sensor interfacing
- Environmental data acquisition
- Python-based dataset preparation
- Decision Tree machine learning
- Model evaluation and independent validation
- Edge AI deployment on ESP32
- Hardware testing and engineering documentation

## Future Improvements

- Collect data across additional independent sessions.
- Evaluate performance under a wider range of lighting conditions.
- Investigate ADC measurement range and sensor calibration.
- Explore model compression and additional TinyML deployment techniques.

## Author

Electrical and Electronics Engineer | Embedded Systems | IoT | Aspiring Embedded AI Engineer
