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

## Lighting Variation and Decision Boundary Test

The deployed ESP32 classifier was evaluated under different ambient lighting conditions to examine its prediction consistency.

### Test Results

| Lighting Condition | Observed ADC Range | Prediction |
|---|---:|---|
| Normal room lighting | 2,239–2,446 | BASELINE |
| Reduced lighting | 165–253 | LOW_LIGHT |
| Bright lighting | 4,095 | BASELINE |

### Decision Boundary Test

The classifier uses a fixed threshold of 1,191 ADC.

| ADC Reading | Predicted Class |
|---:|---|
| 92 | LOW_LIGHT |
| 128 | LOW_LIGHT |
| 1,143 | LOW_LIGHT |
| 1,279 | BASELINE |
| 2,325 | BASELINE |
| 2,337 | BASELINE |

The observed transition occurred between 1,143 and 1,279 ADC, consistent with the configured threshold.

### Engineering Observations

- The classifier produced consistent predictions across the tested lighting conditions.
- Classification was performed locally on the ESP32 without cloud inference.
- The ADC reached its maximum reading of 4,095 under bright illumination, indicating saturation.
- The test covered a limited range of lighting environments and does not establish universal classification performance.

### Conclusion

The deployed classifier successfully distinguished BASELINE and LOW_LIGHT conditions during the lighting variation and decision boundary tests. Further testing under additional environmental conditions is recommended.
