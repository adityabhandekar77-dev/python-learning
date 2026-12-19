import numpy as np

# Training data
X = np.array([1, 2, 3, 4, 5])
Y = np.array([20, 30, 40, 50, 60])

w = 0.0
b = 0.0
n = len(X)

learning_rate = 0.01
epochs = 6000

for epoch in range(epochs):
    # 1. Make predictions
    predictions = w * X + b

    # 2. Calculate error
    error = Y - predictions

    # 3. Calculate loss
    loss = np.mean(error ** 2)

    # 4. Calculate gradients
    dw = -(2/n) * np.dot(X, error)
    db = -(2/n) * np.sum(error)

    # 5. Update parameters
    w = w - learning_rate * dw
    b = b - learning_rate * db

    # Display progress
    if epoch % 100 == 0:
        print(f"Epoch {epoch:4d} | Loss: {loss:.4f} | w: {w:.4f} | b: {b:.4f}")

print("\n---------- Training Completed ----------")
print("Final weight (w):", round(w, 4))
print("Final bias (b):  ", round(b, 4))
print("Final loss:      ", round(loss, 4))

print("\nPredictions:", np.round(w * X + b, 2))
print("Actual Y:   ", Y)