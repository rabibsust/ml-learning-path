#!/usr/bin/env python3
"""
=============================================================================
PROJECT: Build a Neural Network from Scratch
=============================================================================
In this project, you'll implement a neural network using only NumPy.

Goals:
- Implement forward propagation
- Implement backpropagation
- Train on a classification problem
- Visualize decision boundaries

Run: python neural_network_from_scratch.py
=============================================================================
"""

import numpy as np

# =============================================================================
# ACTIVATION FUNCTIONS
# =============================================================================

def sigmoid(z):
    """Sigmoid activation: σ(z) = 1 / (1 + e^(-z))"""
    # Clip to prevent overflow
    z = np.clip(z, -500, 500)
    return 1 / (1 + np.exp(-z))


def sigmoid_derivative(a):
    """Derivative of sigmoid: σ'(z) = σ(z) * (1 - σ(z))"""
    # Note: 'a' is already sigmoid(z)
    return a * (1 - a)


def relu(z):
    """ReLU activation: max(0, z)"""
    return np.maximum(0, z)


def relu_derivative(z):
    """Derivative of ReLU"""
    return (z > 0).astype(float)


# =============================================================================
# YOUR TASK: Complete the NeuralNetwork class
# =============================================================================

class NeuralNetwork:
    """
    A simple feedforward neural network with one hidden layer.

    Architecture: Input -> Hidden (ReLU) -> Output (Sigmoid)

    For binary classification.
    """

    def __init__(self, input_size, hidden_size, output_size=1, learning_rate=0.1):
        """
        Initialize network with random weights.

        Parameters:
            input_size: Number of input features
            hidden_size: Number of neurons in hidden layer
            output_size: Number of output neurons (1 for binary classification)
            learning_rate: Step size for gradient descent
        """
        self.learning_rate = learning_rate

        # Initialize weights with small random values
        # YOUR CODE HERE
        # Hint: Use np.random.randn() * 0.1
        self.W1 = None  # Shape: (input_size, hidden_size)
        self.b1 = None  # Shape: (1, hidden_size)
        self.W2 = None  # Shape: (hidden_size, output_size)
        self.b2 = None  # Shape: (1, output_size)
        # END YOUR CODE

        self.history = []

    def forward(self, X):
        """
        Forward propagation.

        X -> Z1 = X @ W1 + b1 -> A1 = ReLU(Z1)
        -> Z2 = A1 @ W2 + b2 -> A2 = Sigmoid(Z2) -> Output

        Returns:
            A2: Output predictions
        """
        # YOUR CODE HERE
        # Store intermediate values for backpropagation
        self.Z1 = None  # Linear transformation in hidden layer
        self.A1 = None  # ReLU activation
        self.Z2 = None  # Linear transformation in output layer
        self.A2 = None  # Sigmoid activation (final output)
        # END YOUR CODE

        return self.A2

    def backward(self, X, y):
        """
        Backpropagation.

        Compute gradients using chain rule and update weights.

        Parameters:
            X: Input features, shape (n_samples, n_features)
            y: True labels, shape (n_samples, 1)
        """
        m = X.shape[0]  # Number of samples

        # YOUR CODE HERE
        # 1. Output layer gradients
        # dZ2 = A2 - y (for binary cross-entropy with sigmoid)
        dZ2 = None

        # 2. Gradients for W2 and b2
        # dW2 = (1/m) * A1.T @ dZ2
        # db2 = (1/m) * sum(dZ2)
        dW2 = None
        db2 = None

        # 3. Hidden layer gradients
        # dA1 = dZ2 @ W2.T
        # dZ1 = dA1 * relu_derivative(Z1)
        dA1 = None
        dZ1 = None

        # 4. Gradients for W1 and b1
        # dW1 = (1/m) * X.T @ dZ1
        # db1 = (1/m) * sum(dZ1)
        dW1 = None
        db1 = None

        # 5. Update weights
        # W = W - learning_rate * dW

        # END YOUR CODE

    def compute_loss(self, y_true, y_pred):
        """
        Compute binary cross-entropy loss.

        L = -(1/m) * Σ [y*log(ŷ) + (1-y)*log(1-ŷ)]
        """
        m = y_true.shape[0]
        # Clip predictions to prevent log(0)
        y_pred = np.clip(y_pred, 1e-15, 1 - 1e-15)
        # YOUR CODE HERE
        loss = None
        return loss
        # END YOUR CODE

    def fit(self, X, y, n_iterations=1000, print_every=100):
        """
        Train the network.

        Parameters:
            X: Training features
            y: Training labels
            n_iterations: Number of training iterations
            print_every: Print loss every N iterations
        """
        for i in range(n_iterations):
            # Forward pass
            y_pred = self.forward(X)

            # Compute loss
            loss = self.compute_loss(y, y_pred)
            if loss is not None:
                self.history.append(loss)

            # Backward pass
            self.backward(X, y)

            # Print progress
            if (i + 1) % print_every == 0 and loss is not None:
                print(f"  Iteration {i+1}/{n_iterations}, Loss: {loss:.6f}")

        return self

    def predict(self, X):
        """Make predictions (0 or 1)"""
        probabilities = self.forward(X)
        return (probabilities >= 0.5).astype(int)

    def accuracy(self, X, y):
        """Compute classification accuracy"""
        predictions = self.predict(X)
        return np.mean(predictions == y)


# =============================================================================
# DATA GENERATION
# =============================================================================

def generate_circles(n_samples=500, noise=0.1):
    """Generate circular classification data"""
    np.random.seed(42)
    n_samples_per_class = n_samples // 2

    # Inner circle (class 0)
    r1 = np.random.randn(n_samples_per_class) * 0.1 + 0.5
    theta1 = np.random.rand(n_samples_per_class) * 2 * np.pi
    X1 = np.column_stack([r1 * np.cos(theta1), r1 * np.sin(theta1)])
    y1 = np.zeros((n_samples_per_class, 1))

    # Outer circle (class 1)
    r2 = np.random.randn(n_samples_per_class) * 0.1 + 1.5
    theta2 = np.random.rand(n_samples_per_class) * 2 * np.pi
    X2 = np.column_stack([r2 * np.cos(theta2), r2 * np.sin(theta2)])
    y2 = np.ones((n_samples_per_class, 1))

    # Combine
    X = np.vstack([X1, X2])
    y = np.vstack([y1, y2])

    # Add noise
    X += np.random.randn(*X.shape) * noise

    # Shuffle
    indices = np.random.permutation(n_samples)
    return X[indices], y[indices]


def generate_xor(n_samples=400, noise=0.2):
    """Generate XOR classification data"""
    np.random.seed(42)
    n_per_quadrant = n_samples // 4

    # Four quadrants
    X = []
    y = []

    for (cx, cy), label in [((1, 1), 1), ((-1, -1), 1),
                            ((1, -1), 0), ((-1, 1), 0)]:
        x = np.random.randn(n_per_quadrant, 2) * noise + [cx, cy]
        X.append(x)
        y.append(np.full((n_per_quadrant, 1), label))

    X = np.vstack(X)
    y = np.vstack(y)

    indices = np.random.permutation(len(X))
    return X[indices], y[indices]


# =============================================================================
# MAIN
# =============================================================================

def main():
    print("=" * 60)
    print("  Project: Neural Network from Scratch")
    print("=" * 60)

    # Generate data
    print("\n1. Generating data (XOR pattern)...")
    X, y = generate_xor(n_samples=400)
    print(f"   - {X.shape[0]} samples, {X.shape[1]} features")

    # Split data
    print("\n2. Splitting into train/test...")
    split = int(0.8 * len(X))
    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]
    print(f"   - Train: {len(X_train)} samples")
    print(f"   - Test: {len(X_test)} samples")

    # Create and train model
    print("\n3. Training neural network...")
    print("   Architecture: 2 -> 8 -> 1")

    nn = NeuralNetwork(
        input_size=2,
        hidden_size=8,
        output_size=1,
        learning_rate=0.5
    )
    nn.fit(X_train, y_train, n_iterations=1000, print_every=200)

    # Evaluate
    print("\n4. Evaluating model...")
    train_acc = nn.accuracy(X_train, y_train)
    test_acc = nn.accuracy(X_test, y_test)

    if train_acc > 0:
        print(f"   - Train Accuracy: {train_acc*100:.1f}%")
        print(f"   - Test Accuracy: {test_acc*100:.1f}%")
    else:
        print("   ⚠️  Model not implemented correctly yet!")

    # Results
    print("\n" + "=" * 60)
    if test_acc > 0.9:
        print("  🎉 Excellent! Your neural network learned XOR!")
        print("     This is impossible with a single perceptron!")
    elif test_acc > 0.7:
        print("  🔧 Good progress! Try adjusting hyperparameters.")
    elif train_acc > 0:
        print("  📈 Model is learning. Might need more iterations.")
    else:
        print("  📝 Complete the NeuralNetwork class to see results!")
    print("=" * 60)

    # Optional: Visualize
    try:
        import matplotlib.pyplot as plt

        print("\n5. Plotting results...")
        fig, axes = plt.subplots(1, 3, figsize=(15, 4))

        # Plot 1: Data
        axes[0].scatter(X[y.flatten()==0, 0], X[y.flatten()==0, 1],
                       c='blue', label='Class 0', alpha=0.5)
        axes[0].scatter(X[y.flatten()==1, 0], X[y.flatten()==1, 1],
                       c='red', label='Class 1', alpha=0.5)
        axes[0].set_title('Data')
        axes[0].legend()

        # Plot 2: Decision boundary
        if nn.W1 is not None:
            h = 0.1
            x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
            y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
            xx, yy = np.meshgrid(np.arange(x_min, x_max, h),
                                np.arange(y_min, y_max, h))
            grid = np.c_[xx.ravel(), yy.ravel()]
            Z = nn.forward(grid)
            Z = Z.reshape(xx.shape)
            axes[1].contourf(xx, yy, Z, levels=[0, 0.5, 1],
                           colors=['blue', 'red'], alpha=0.3)
            axes[1].scatter(X_test[:, 0], X_test[:, 1],
                          c=y_test.flatten(), cmap='RdBu')
        axes[1].set_title('Decision Boundary')

        # Plot 3: Loss
        if nn.history:
            axes[2].plot(nn.history)
            axes[2].set_xlabel('Iteration')
            axes[2].set_ylabel('Loss')
            axes[2].set_title('Training Loss')

        plt.tight_layout()
        plt.savefig('neural_network_results.png', dpi=100)
        print("   Saved: neural_network_results.png")
        plt.show()

    except ImportError:
        print("\n   (Install matplotlib to see plots: pip install matplotlib)")


if __name__ == "__main__":
    main()
