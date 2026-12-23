import numpy as np
from sklearn.model_selection import train_test_split


X = np.array([
    [2, 60, 6],
    [4, 75, 7],
    [5, 80, 8],
    [6, 90, 7],
    [3, 65, 6],
    [7, 85, 8],
    [8, 95, 7],
    [1, 50, 5],
    [5, 70, 7],
    [9, 92, 8],
    [3, 55, 6],
    [6, 88, 9],
    [4, 72, 6],
    [7, 78, 8],
    [2, 68, 7],
    [8, 89, 6],
    [5, 82, 9],
    [9, 98, 8],
    [1, 45, 5],
    [6, 76, 7]
], dtype=float)

Y = np.array([
    45, 55, 60, 70, 50,
    75, 85, 35, 58, 90,
    42, 72, 53, 76, 48,
    82, 65, 95, 30, 68
], dtype=float)


X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42
)

mean = np.mean(X_train, axis=0)
std = np.std(X_train, axis=0)

X_train_scaled = (X_train - mean) / std
X_test_scaled = (X_test - mean) / std


W = np.zeros(X_train.shape[1])
b = 0.0

learning_rate = 0.01
epochs = 5000
n = len(X_train)


for epoch in range(epochs):

    predictions = np.dot(X_train_scaled, W) + b
    error = predictions - Y_train

    loss = np.mean(error ** 2)

    dW = (2 / n) * np.dot(X_train_scaled.T, error)
    db = (2 / n) * np.sum(error)

    W -= learning_rate * dW
    b -= learning_rate * db


Y_pred = np.dot(X_test_scaled, W) + b


mae = np.mean(np.abs(Y_test - Y_pred))
mse = np.mean((Y_test - Y_pred) ** 2)
rmse = np.sqrt(mse)

print("Actual values:    ", Y_test)
print("Predicted values: ", Y_pred)

print("\nMAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)