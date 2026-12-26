import joblib
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

model = joblib.load("models/ldr_classifier.pkl")

plt.figure(figsize=(10, 6))

plot_tree(
    model,
    feature_names=["Light_ADC"],
    class_names=model.classes_,
    filled=True,
    rounded=True
)

plt.title("LDR Environmental Classification Decision Tree")
plt.tight_layout()

plt.savefig("plots/decision_tree.png")
plt.show()