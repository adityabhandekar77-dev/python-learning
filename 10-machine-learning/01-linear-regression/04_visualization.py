
import numpy as np
import matplotlib.pyplot as plt


X = np.array([1, 2, 3, 4, 5])
Y = np.array([20, 30, 40, 50, 60])


w = 10.0
b = 10.0


predictions = w * X + b


plt.scatter(X, Y, color="blue", label="Actual Marks", s=80)


plt.plot(X, predictions, color="red", label="Predicted Marks", linewidth=2)


plt.title("Linear Regression — Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.legend()
plt.grid(True, alpha=0.3)


plt.show()
