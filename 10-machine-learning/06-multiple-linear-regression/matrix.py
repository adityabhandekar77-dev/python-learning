
import numpy as np


X = np.array([
    [2, 60, 6],
    [4, 75, 7],
    [5, 80, 8],
    [6, 90, 7],
    [3, 65, 6]
], dtype=float)

Y = np.array([45, 55, 60, 70, 50], dtype=float)


mean = np.mean(X, axis=0)
std = np.std(X, axis=0)

X_scaled = (X - mean) / std


W = np.zeros(X_scaled.shape[1])
b = 0.0

learning_rate = 0.01
epochs = 10000
n = X_scaled.shape[0]


for epoch in range(epochs):

    
    predictions = np.dot(X_scaled, W) + b


    error = predictions - Y
    loss = np.mean(error ** 2)

    
    dW = (2 / n) * np.dot(X_scaled.T, error)
    db = (2 / n) * np.sum(error)

    
    W = W - learning_rate * dW
    b = b - learning_rate * db

    if epoch % 1000 == 0:
        print(f"Epoch {epoch:5d} | Loss: {loss:.4f}")


print("\nScaled Weights:", W)
print("Bias:", b)

print("\nPredictions:", np.dot(X_scaled, W) + b)


new_student = np.array([[5, 85, 7]], dtype=float)
new_student_scaled = (new_student - mean) / std

prediction = np.dot(new_student_scaled, W) + b

print("\nPredicted marks:", prediction[0])
