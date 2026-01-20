#!/usr/bin/env python3
"""
=============================================================================
EXERCISES: Machine Learning Basics
=============================================================================
Complete these exercises to practice ML concepts.

Instructions:
1. Read each exercise description
2. Write your solution using NumPy
3. Run the file to check your answers: python 01_ml_exercises.py
=============================================================================
"""

import numpy as np

def check(name, expected, actual, rtol=1e-5):
    """Helper function to check answers"""
    try:
        if np.allclose(expected, actual, rtol=rtol):
            print(f"✅ {name}: Correct!")
            return True
        else:
            print(f"❌ {name}: Expected {expected}, got {actual}")
            return False
    except:
        print(f"❌ {name}: Expected {expected}, got {actual}")
        return False

def main():
    print("=" * 60)
    print("  Machine Learning Basics - Exercises")
    print("=" * 60)

    score = 0
    total = 8

    # =========================================================================
    # EXERCISE 1: Train-Test Split
    # =========================================================================
    print("\n--- Exercise 1: Manual Train-Test Split ---")
    print("Split data into 80% train, 20% test")
    print("X has 100 samples. Return indices for train and test.")

    def train_test_split_indices(n_samples, test_ratio=0.2):
        """Return train and test indices for a dataset of n_samples"""
        # YOUR CODE HERE
        # Hint: First 80% for train, last 20% for test
        train_indices = None
        test_indices = None
        # END YOUR CODE
        return train_indices, test_indices

    train_idx, test_idx = train_test_split_indices(100, 0.2)
    if len(train_idx) == 80 and len(test_idx) == 20:
        print("✅ Correct split sizes!")
        score += 1
    else:
        print(f"❌ Expected 80 train, 20 test, got {len(train_idx) if train_idx else 0}, {len(test_idx) if test_idx else 0}")

    # =========================================================================
    # EXERCISE 2: Mean Squared Error
    # =========================================================================
    print("\n--- Exercise 2: Compute MSE ---")
    print("Implement Mean Squared Error: MSE = (1/n) * Σ(y - ŷ)²")

    def mse(y_true, y_pred):
        """Compute Mean Squared Error"""
        # YOUR CODE HERE
        error = None
        # END YOUR CODE
        return error

    y_true = np.array([1, 2, 3, 4, 5])
    y_pred = np.array([1.1, 2.0, 2.9, 4.2, 4.8])
    expected_mse = 0.018

    result = mse(y_true, y_pred)
    if check("MSE", expected_mse, result, rtol=0.01):
        score += 1

    # =========================================================================
    # EXERCISE 3: Gradient of MSE
    # =========================================================================
    print("\n--- Exercise 3: Gradient of MSE for Linear Regression ---")
    print("For y = wx, compute ∂MSE/∂w")
    print("Hint: ∂MSE/∂w = (-2/n) * Σ x(y - wx)")

    def mse_gradient(x, y, w):
        """Compute gradient of MSE with respect to w for y = wx"""
        # YOUR CODE HERE
        n = len(x)
        gradient = None
        # END YOUR CODE
        return gradient

    x = np.array([1, 2, 3, 4, 5])
    y = np.array([2, 4, 6, 8, 10])  # y = 2x
    w = 1.5  # Current weight (not optimal)

    gradient = mse_gradient(x, y, w)
    expected_gradient = -11.0  # Calculated: (-2/5) * sum(x*(y-wx))

    if check("MSE gradient", expected_gradient, gradient, rtol=0.1):
        score += 1

    # =========================================================================
    # EXERCISE 4: Feature Scaling
    # =========================================================================
    print("\n--- Exercise 4: Z-Score Normalization ---")
    print("Standardize features to mean=0, std=1")
    print("Formula: z = (x - mean) / std")

    def standardize(X):
        """Standardize features to zero mean and unit variance"""
        # YOUR CODE HERE
        X_scaled = None
        # END YOUR CODE
        return X_scaled

    X = np.array([[1, 100], [2, 200], [3, 300], [4, 400], [5, 500]])
    X_scaled = standardize(X)

    if X_scaled is not None:
        mean_check = np.abs(np.mean(X_scaled, axis=0)) < 1e-10
        std_check = np.abs(np.std(X_scaled, axis=0) - 1) < 1e-10
        if np.all(mean_check) and np.all(std_check):
            print("✅ Standardization correct!")
            score += 1
        else:
            print(f"❌ Mean should be ~0, std should be ~1")
    else:
        print("❌ X_scaled is None")

    # =========================================================================
    # EXERCISE 5: Simple Linear Regression Prediction
    # =========================================================================
    print("\n--- Exercise 5: Linear Regression Prediction ---")
    print("Given weights w and bias b, compute predictions ŷ = Xw + b")

    def predict(X, w, b):
        """Linear regression prediction"""
        # YOUR CODE HERE
        y_pred = None
        # END YOUR CODE
        return y_pred

    X = np.array([[1], [2], [3], [4], [5]])
    w = np.array([2.0])
    b = 1.0
    expected_pred = np.array([3.0, 5.0, 7.0, 9.0, 11.0])

    predictions = predict(X, w, b)
    if check("Predictions", expected_pred, predictions):
        score += 1

    # =========================================================================
    # EXERCISE 6: R-squared Score
    # =========================================================================
    print("\n--- Exercise 6: R-squared Score ---")
    print("Compute R² = 1 - (SS_res / SS_tot)")
    print("  SS_res = Σ(y - ŷ)²")
    print("  SS_tot = Σ(y - mean(y))²")

    def r_squared(y_true, y_pred):
        """Compute R-squared score"""
        # YOUR CODE HERE
        r2 = None
        # END YOUR CODE
        return r2

    y_true = np.array([3, 5, 7, 9, 11])
    y_pred = np.array([3.1, 5.0, 6.9, 9.1, 10.9])

    r2 = r_squared(y_true, y_pred)
    expected_r2 = 0.997  # Very good fit

    if r2 is not None and abs(r2 - expected_r2) < 0.01:
        print(f"✅ R² correct: {r2:.4f}")
        score += 1
    else:
        print(f"❌ R² expected ~{expected_r2}, got {r2}")

    # =========================================================================
    # EXERCISE 7: Gradient Descent Step
    # =========================================================================
    print("\n--- Exercise 7: One Gradient Descent Step ---")
    print("Update weight: w_new = w - learning_rate * gradient")

    def gradient_descent_step(w, gradient, learning_rate):
        """Perform one gradient descent update"""
        # YOUR CODE HERE
        w_new = None
        # END YOUR CODE
        return w_new

    w = 1.0
    gradient = 2.0
    lr = 0.1
    expected_w = 0.8  # 1.0 - 0.1 * 2.0

    w_new = gradient_descent_step(w, gradient, lr)
    if check("Updated weight", expected_w, w_new):
        score += 1

    # =========================================================================
    # EXERCISE 8: Cross-Validation Folds
    # =========================================================================
    print("\n--- Exercise 8: Create K-Fold Indices ---")
    print("Split 10 samples into 5 folds, return fold indices")

    def create_folds(n_samples, n_folds):
        """Create fold indices for k-fold cross-validation"""
        # YOUR CODE HERE
        # Return list of arrays, each containing indices for one fold
        folds = None
        # Hint: Use np.array_split
        # END YOUR CODE
        return folds

    folds = create_folds(10, 5)
    if folds is not None and len(folds) == 5:
        fold_sizes = [len(f) for f in folds]
        if all(s == 2 for s in fold_sizes):
            print("✅ Folds created correctly!")
            score += 1
        else:
            print(f"❌ Each fold should have 2 samples, got sizes {fold_sizes}")
    else:
        print("❌ Expected 5 folds")

    # =========================================================================
    # RESULTS
    # =========================================================================
    print("\n" + "=" * 60)
    print(f"  Final Score: {score}/{total}")
    print("=" * 60)

    if score == total:
        print("🎉 Perfect! You've mastered ML basics!")
    elif score >= total * 0.7:
        print("👍 Good job! Review the exercises you missed.")
    else:
        print("📚 Keep practicing! Review the ML lessons.")

if __name__ == "__main__":
    main()
