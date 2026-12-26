#define LDR_PIN 34

const int LIGHT_THRESHOLD = 1191;

void setup() {
  Serial.begin(115200);

  analogReadResolution(12);
  pinMode(LDR_PIN, INPUT);

  Serial.println("TINYML ENVIRONMENTAL CLASSIFIER");
  Serial.println("--------------------------------");
  Serial.println("Model: LDR Decision Tree");
  Serial.println("Threshold: 1191 ADC");
}

void loop() {
  int lightValue = analogRead(LDR_PIN);

  String prediction;

  if (lightValue <= LIGHT_THRESHOLD) {
    prediction = "LOW_LIGHT";
  } else {
    prediction = "BASELINE";
  }

  Serial.print("Light ADC: ");
  Serial.print(lightValue);

  Serial.print(" | Prediction: ");
  Serial.println(prediction);

  delay(2500);
}