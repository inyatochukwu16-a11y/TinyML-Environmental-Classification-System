
#include <DHT.h>

#define DHT_PIN 4
#define DHT_TYPE DHT11
#define LDR_PIN 34

DHT dht(DHT_PIN, DHT_TYPE);

String selectedLabel = "BASELINE";
bool collecting = true;

unsigned long previousMillis = 0;
const unsigned long INTERVAL = 2500;

void setup() {
  Serial.begin(115200);

  analogReadResolution(12);
  pinMode(LDR_PIN, INPUT);

  dht.begin();

  Serial.println("TINYML ENVIRONMENTAL DATA COLLECTOR");
  Serial.println("Commands: B=BASELINE, L=LOW_LIGHT, W=WARM, S=STOP");
}

void loop() {
  while (Serial.available()) {
    char command = Serial.read();

    if (command == 'B') {
      selectedLabel = "BASELINE";
      collecting = true;
    }
    else if (command == 'L') {
      selectedLabel = "LOW_LIGHT";
      collecting = true;
    }
    else if (command == 'W') {
      selectedLabel = "WARM";
      collecting = true;
    }
    else if (command == 'S') {
      collecting = false;
      Serial.println("COLLECTION STOPPED");
    }
  }

  if (!collecting) return;

  unsigned long currentMillis = millis();

  if (currentMillis - previousMillis >= INTERVAL) {
    previousMillis = currentMillis;

    float temperature = dht.readTemperature();
    float humidity = dht.readHumidity();
    int lightValue = analogRead(LDR_PIN);

    if (isnan(temperature) || isnan(humidity)) {
      Serial.println("ERROR: DHT11 reading failed.");
      return;
    }

    Serial.print(currentMillis);
    Serial.print(",");
    Serial.print(temperature, 1);
    Serial.print(",");
    Serial.print(humidity, 1);
    Serial.print(",");
    Serial.print(lightValue);
    Serial.print(",");
    Serial.println(selectedLabel);
  }
}