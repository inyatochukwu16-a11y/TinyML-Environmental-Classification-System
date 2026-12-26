
import serial
import csv
import os
import time

PORT = "COM3"
BAUD_RATE = 115200
OUTPUT_FILE = "dataset/validation_data.csv"

LABELS = {
    "B": "BASELINE",
    "L": "LOW_LIGHT",
    "W": "WARM"
}

os.makedirs("dataset", exist_ok=True)

print("TINYML VALIDATION DATA LOGGER")
print("-----------------------------")
print("B = BASELINE")
print("L = LOW_LIGHT")
print("W = WARM")

command = input("\nSelect collection class: ").strip().upper()

if command not in LABELS:
    print("Invalid selection.")
    raise SystemExit

label = LABELS[command]

try:
    esp32 = serial.Serial(PORT, BAUD_RATE, timeout=2)
    time.sleep(2)

    esp32.reset_input_buffer()
    esp32.write((command + "\n").encode())

    print(f"\nESP32 collection label: {label}")
    print("Collecting readings. Press CTRL+C to stop.")

    file_exists = os.path.exists(OUTPUT_FILE)

    with open(OUTPUT_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(OUTPUT_FILE) == 0:
            writer.writerow([
                "Time_ms",
                "Temperature_C",
                "Humidity_Percent",
                "Light_ADC",
                "Label"
            ])

        while True:
            line = esp32.readline().decode(
                "utf-8", errors="ignore"
            ).strip()

            if not line:
                continue

            parts = line.split(",")

            if len(parts) != 5:
                print("RAW:", line)
                continue

            try:
                time_ms = int(parts[0])
                temperature = float(parts[1])
                humidity = float(parts[2])
                light = int(parts[3])
                received_label = parts[4]

                if received_label != label:
                    continue

                writer.writerow([
                    time_ms,
                    temperature,
                    humidity,
                    light,
                    received_label
                ])

                file.flush()

                print(
                    f"{received_label} | "
                    f"{temperature} C | "
                    f"{humidity}% | "
                    f"LDR: {light}"
                )

            except ValueError:
                continue

except serial.SerialException as error:
    print("Serial error:", error)

except KeyboardInterrupt:
    print("\nCollection stopped.")

finally:
    if "esp32" in locals() and esp32.is_open:
        esp32.close()

    print("Serial connection closed.")
