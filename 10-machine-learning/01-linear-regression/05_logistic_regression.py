
import numpy as np


X = np.array([1, 2, 3, 4, 5, 6], dtype=float)
Y = np.array([0, 0, 0, 1, 1, 1], dtype=int)




def sigmoid(z):
    # Prevent numerical overflow for very large values
    z = np.clip(z, -500, 500)
    return 1 / (1 + np.exp(-z))

def binary_cross_entropy(Y, predictions):
    epsilon = 1e-15

    predictions = np.clip(
        predictions,
        epsilon,
        1 - epsilon
    )

    loss = -np.mean(
        Y * np.log(predictions)
        + (1 - Y) * np.log(1 - predictions)
    )

    return loss


def train_model(X, Y, learning_rate=0.01, epochs=5000):

    # Initialise parameters
    w = 0.0
    b = 0.0

    # Initial loss
    initial_predictions = sigmoid(w * X + b)
    initial_loss = binary_cross_entropy(Y, initial_predictions)

    print(f"Initial Loss: {initial_loss:.4f}\n")

    for epoch in range(epochs):

        
        predictions = sigmoid(w * X + b)

        
        error = predictions - Y

        
        dw = np.mean(X * error)
        db = np.mean(error)

        
        w -= learning_rate * dw
        b -= learning_rate * db

        # Display training progress
        if (epoch + 1) % 500 == 0:
            updated_predictions = sigmoid(w * X + b)
            loss = binary_cross_entropy(Y, updated_predictions)

            print(
                f"Epoch {epoch + 1:4d} | "
                f"Loss: {loss:.4f} | "
                f"Weight: {w:.4f} | "
                f"Bias: {b:.4f}"
            )

    return w, b


def predict_probability(X, w, b):
    return sigmoid(w * X + b)


def predict_class(X, w, b, threshold=0.5):
    probabilities = predict_probability(X, w, b)
    return (probabilities >= threshold).astype(int)


def calculate_accuracy(actual, predicted):
    return np.mean(actual == predicted) * 100


if __name__ == "__main__":

    print("LOGISTIC REGRESSION TRAINING")
    print("--------------------------------")

    # Train model
    w, b = train_model(X, Y)

    # Generate final predictions
    probabilities = predict_probability(X, w, b)
    predictions = predict_class(X, w, b)

    # Calculate accuracy
    accuracy = calculate_accuracy(Y, predictions)

    print("\nTRAINING RESULTS")
    print("--------------------------------")
    print("Final Weight:", round(w, 4))
    print("Final Bias:", round(b, 4))
    print("Final Probabilities:", np.round(probabilities, 4))
    print("Predicted Classes:", predictions)
    print("Actual Classes:   ", Y)
    print(f"Training Accuracy: {accuracy:.2f}%")

    # Predict for a new student
    new_hours = 7

    new_probability = predict_probability(new_hours, w, b)
    new_prediction = predict_class(new_hours, w, b)

    print("\nNEW STUDENT PREDICTION")
    print("--------------------------------")
    print("Study Hours:", new_hours)
    print(f"Pass Probability: {new_probability:.4f}")
    print(
        "Predicted Result:",
        "Pass" if new_prediction == 1 else "Fail"
    )
