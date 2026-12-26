#include "model_parameters.h"

#define LDR_PIN 34

void setup() {
  Serial.begin(115200);

  analogReadResolution(12);
  pinMode(LDR_PIN, INPUT);

  Serial.println("TINYML ENVIRONMENTAL CLASSIFIER");
  Serial.println("--------------------------------");
  Serial.println("Model: Python-exported Decision Tree");
  Serial.print("Threshold: ");
  Serial.println(LIGHT_THRESHOLD);
}

void loop() {
  int lightValue = analogRead(LDR_PIN);

  const char* prediction;

  if (lightValue <= LIGHT_THRESHOLD) {
    prediction = LOW_LIGHT_LABEL;
  } else {
    prediction = BASELINE_LABEL;
  }

  Serial.print("Light ADC: ");
  Serial.print(lightValue);

  Serial.print(" | Prediction: ");
  Serial.println(prediction);

  delay(2500);
}