import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dataset/environmental_data.csv")

plt.figure(figsize=(8, 5))

for label in df["Label"].unique():
    subset = df[df["Label"] == label]

    plt.hist(
        subset["Light_ADC"],
        bins=15,
        alpha=0.6,
        label=label,
        edgecolor="black"
    )

plt.title("LDR Distribution by Environmental Class")
plt.xlabel("Light Sensor Reading (ADC)")
plt.ylabel("Frequency")
plt.legend()

plt.tight_layout()
plt.savefig("plots/ldr_distribution.png")
plt.show()
