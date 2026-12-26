# ESP32 Model Deployment Test Report

## 1. Objective
To verify that the trained LDR-based Decision Tree classifier operates correctly on the ESP32 using local sensor readings.

## 2. Deployment Configuration
- Microcontroller: ESP32 DOIT DevKit V1
- Sensor: Light Dependent Resistor (LDR)
- Analog input: GPIO34
- ADC resolution: 12-bit
- Classification threshold: 1191 ADC
- Sampling interval: 2.5 seconds
- Model: LDR-only Decision Tree

## 3. Classification Rule

- Light ADC ≤ 1191: LOW_LIGHT
- Light ADC > 1191: BASELINE

## 4. Test Results

| Test Condition | Observed ADC Range | Prediction | Result |
|---|---:|---|---|
| Normal room lighting | 1683–1697 | BASELINE | PASS |
| LDR covered | 0 | LOW_LIGHT | PASS |

## 5. Observations
The ESP32 correctly classified both tested environmental conditions.

The covered LDR produced an ADC reading of zero, indicating that the sensor-divider and ADC combination reached the lower measurement limit under this condition.

## 6. Conclusion
The trained classification rule was successfully deployed and executed locally on the ESP32. Both initial hardware classification tests passed.

Further testing under different lighting conditions and independent collection sessions is recommended.

## 7. Limitations
- Testing covered two controlled lighting conditions.
- The LDR readings are raw ADC values, not calibrated lux measurements.
- ADC saturation at the lower limit may reduce measurement detail in very dark conditions.
- The classifier has not yet been evaluated across a broad range of environments.
