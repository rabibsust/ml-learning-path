#!/usr/bin/env python3
"""
=============================================================================
PROJECT: Build Linear Regression from Scratch
=============================================================================
In this project, you'll implement linear regression using only NumPy.

Goals:
- Implement gradient descent optimization
- Train a model on real(ish) data
- Evaluate model performance
- Visualize results

Run: python linear_regression_from_scratch.py
=============================================================================
"""

import numpy as np

# =============================================================================
# YOUR TASK: Complete the LinearRegression class
# =============================================================================

class LinearRegression:
    """
    Linear Regression using Gradient Descent

    Implements: ŷ = Xw + b

    Attributes:
        weights: Weight vector
        bias: Bias term
        learning_rate: Step size for gradient descent
        n_iterations: Number of training iterations
        history: Training loss history
    """

    def __init__(self, learning_rate=0.01, n_iterations=1000):
        self.learning_rate = learning_rate
        self.n_iterations = n_iterations
        self.weights = None
        self.bias = None
        self.history = []

    def fit(self, X, y):
        """
        Train the model using gradient descent.

        Parameters:
            X: Training features, shape (n_samples, n_features)
            y: Target values, shape (n_samples,)
        """
        n_samples, n_features = X.shape

        # Initialize weights and bias
        # YOUR CODE HERE
        self.weights = np.zeros(n_features)
        self.bias = 0
        # END YOUR CODE

        # Gradient descent loop
        for i in range(self.n_iterations):
            # 1. Compute predictions
            # YOUR CODE HERE
            y_pred = None  # ŷ = Xw + b
            # END YOUR CODE

            # 2. Compute gradients
            # dw = (1/n) * X^T @ (y_pred - y)
            # db = (1/n) * sum(y_pred - y)
            # YOUR CODE HERE
            dw = None
            db = None
            # END YOUR CODE

            # 3. Update weights and bias
            # w = w - lr * dw
            # b = b - lr * db
            # YOUR CODE HERE

            # END YOUR CODE

            # Track loss
            loss = self._mse(y, y_pred)
            self.history.append(loss)

            # Print progress every 100 iterations
            if (i + 1) % 100 == 0:
                print(f"  Iteration {i+1}/{self.n_iterations}, Loss: {loss:.6f}")

        return self

    def predict(self, X):
        """Make predictions"""
        # YOUR CODE HERE
        return None  # ŷ = Xw + b
        # END YOUR CODE

    def _mse(self, y_true, y_pred):
        """Compute Mean Squared Error"""
        # YOUR CODE HERE
        return None
        # END YOUR CODE

    def score(self, X, y):
        """Compute R-squared score"""
        y_pred = self.predict(X)
        # YOUR CODE HERE
        # R² = 1 - (SS_res / SS_tot)
        # SS_res = sum((y - y_pred)²)
        # SS_tot = sum((y - mean(y))²)
        r2 = None
        return r2
        # END YOUR CODE


# =============================================================================
# TESTING YOUR IMPLEMENTATION
# =============================================================================

def generate_data(n_samples=200, n_features=1, noise=0.5):
    """Generate synthetic data for testing"""
    np.random.seed(42)
    X = np.random.randn(n_samples, n_features) * 2
    # True relationship: y = 3*x1 + 2*x2 + ... + 5 + noise
    true_weights = 3 * np.ones(n_features)
    true_bias = 5
    y = X @ true_weights + true_bias + np.random.randn(n_samples) * noise
    return X, y, true_weights, true_bias


def main():
    print("=" * 60)
    print("  Project: Linear Regression from Scratch")
    print("=" * 60)

    # Generate data
    print("\n1. Generating synthetic data...")
    X, y, true_w, true_b = generate_data(n_samples=200, n_features=1)
    print(f"   - {X.shape[0]} samples, {X.shape[1]} feature(s)")
    print(f"   - True weights: {true_w}")
    print(f"   - True bias: {true_b}")

    # Split data
    print("\n2. Splitting into train/test...")
    split = int(0.8 * len(X))
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]
    print(f"   - Train: {len(X_train)} samples")
    print(f"   - Test: {len(X_test)} samples")

    # Train model
    print("\n3. Training model...")
    model = LinearRegression(learning_rate=0.1, n_iterations=500)
    model.fit(X_train, y_train)

    # Evaluate
    print("\n4. Evaluating model...")
    if model.weights is not None:
        print(f"   - Learned weights: {model.weights}")
        print(f"   - Learned bias: {model.bias}")

    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)

    if train_score is not None:
        print(f"\n   - Train R²: {train_score:.4f}")
        print(f"   - Test R²: {test_score:.4f}")
    else:
        print("\n   ⚠️  Model not implemented correctly yet!")

    # Results
    print("\n" + "=" * 60)
    if train_score is not None and train_score > 0.9:
        print("  🎉 Excellent! Your implementation works!")
        print(f"     Model learned: y = {model.weights[0]:.2f}*x + {model.bias:.2f}")
        print(f"     True function: y = {true_w[0]:.2f}*x + {true_b:.2f}")
    elif train_score is not None:
        print("  🔧 Model is working but could be improved.")
        print("     Try adjusting learning rate or iterations.")
    else:
        print("  📝 Complete the LinearRegression class to see results!")
    print("=" * 60)

    # Optional: Plot if matplotlib available
    try:
        import matplotlib.pyplot as plt
        print("\n5. Plotting results...")

        fig, axes = plt.subplots(1, 2, figsize=(12, 4))

        # Plot 1: Data and predictions
        axes[0].scatter(X_test, y_test, alpha=0.5, label='Test data')
        if model.weights is not None:
            X_line = np.linspace(X.min(), X.max(), 100).reshape(-1, 1)
            y_line = model.predict(X_line)
            axes[0].plot(X_line, y_line, 'r-', linewidth=2, label='Prediction')
        axes[0].set_xlabel('X')
        axes[0].set_ylabel('y')
        axes[0].set_title('Linear Regression Fit')
        axes[0].legend()

        # Plot 2: Loss history
        if model.history:
            axes[1].plot(model.history)
            axes[1].set_xlabel('Iteration')
            axes[1].set_ylabel('MSE Loss')
            axes[1].set_title('Training Loss')

        plt.tight_layout()
        plt.savefig('linear_regression_results.png', dpi=100)
        print("   Saved: linear_regression_results.png")
        plt.show()

    except ImportError:
        print("\n   (Install matplotlib to see plots: pip install matplotlib)")


if __name__ == "__main__":
    main()
