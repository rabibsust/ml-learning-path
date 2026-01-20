#!/usr/bin/env python3
"""
=============================================================================
ML BASICS - LESSON 2: Linear Regression
=============================================================================
Interactive lesson covering linear regression from theory to implementation.

Run this file: python 02_linear_regression.py

Note: This lesson uses NumPy for demonstrations.
Install if needed: pip install numpy
=============================================================================
"""

import numpy as np

def print_section(title):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)

def interactive_check(question, correct_answer, hint=""):
    """Interactive quiz function"""
    print(f"\n>>> QUICK CHECK: {question}")
    user_answer = input("Your answer: ").strip()
    if user_answer.lower() == str(correct_answer).lower():
        print("[CORRECT] Great job!")
        return True
    else:
        print(f"[X] Not quite. The answer is: {correct_answer}")
        if hint:
            print(f"   Hint: {hint}")
        return False

def main():
    print_section("ML BASICS LESSON 2: Linear Regression")

    print("""
    Welcome to Linear Regression!

    Linear regression is often called the "Hello World" of machine learning.
    It's simple, interpretable, and the foundation for many other algorithms.

    In this lesson, you'll learn:
    * Simple linear regression (one feature)
    * Multiple linear regression (multiple features)
    * Cost function (Mean Squared Error)
    * Normal equation (closed-form solution)
    * Feature scaling
    * Evaluation metrics (R-squared, MAE, MSE, RMSE)
    * Hands-on implementation with NumPy

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: What is Linear Regression?
    # =========================================================================
    print_section("1. What is Linear Regression?")

    print("""
    Linear Regression finds the best LINEAR relationship between:
    - Input features (X)
    - Output/target (y)

    +=========================================================================+
    |                        THE CORE IDEA                                    |
    +=========================================================================+

    Given data points, find the best-fitting LINE!

         y
         ^
         |           .  .
         |        .      *   <-- Data points
         |     .   .   .
         |  .    .   /
         |    . .  /    <-- Best fit line: y = mx + b
         |     . /
         |    ./
         |   /.
         | /
         +-------------------------> x

    The line that MINIMIZES the total prediction error.

    +=========================================================================+
    """)

    print("""
    Real-World Examples:

    +------------------------------------------------------------------+
    | Scenario              | Input (X)              | Output (y)      |
    +------------------------------------------------------------------+
    | House pricing         | Square footage, rooms  | Price           |
    | Salary prediction     | Years experience       | Salary          |
    | Sales forecasting     | Ad spending            | Revenue         |
    | Grade prediction      | Hours studied          | Test score      |
    +------------------------------------------------------------------+

    Why "Linear"?
    - Output is a LINEAR combination of inputs
    - y = w1*x1 + w2*x2 + ... + wn*xn + b
    - The relationship is a straight line (or hyperplane in higher dimensions)
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: Simple Linear Regression
    # =========================================================================
    print_section("2. Simple Linear Regression")

    print("""
    Simple Linear Regression: ONE input feature

    +=========================================================================+
    |                           THE MODEL                                     |
    +=========================================================================+

                        y = w * x + b

    Where:
    - y: Predicted output (dependent variable)
    - x: Input feature (independent variable)
    - w: Weight (slope) - how much y changes when x increases by 1
    - b: Bias (intercept) - value of y when x = 0

    Also written as: h(x) = wx + b   or   y_hat = wx + b

    +=========================================================================+
    """)

    print("""
    Geometric Interpretation:

         y
         ^
         |                   /
         |                 /
         |               /  <- slope = w = rise/run
         |             /
         |           /
         |         /
         |       /
         | b ->/*        <- y-intercept = b
         |   /
         +-------------------------> x

    - Slope (w): Steepness of the line
      * w > 0: Line goes up (positive correlation)
      * w < 0: Line goes down (negative correlation)
      * w = 0: Flat line (no correlation)

    - Intercept (b): Where line crosses y-axis
    """)

    # Generate example data
    np.random.seed(42)
    X_simple = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    y_simple = 2 * X_simple + 3 + np.random.randn(10) * 1.5

    print("\n    Example Dataset:")
    print("    " + "-" * 50)
    print(f"    X (Hours studied):  {X_simple}")
    print(f"    y (Test scores):    {np.round(y_simple, 1)}")
    print("    " + "-" * 50)
    print("\n    True relationship: y = 2x + 3 (with some noise)")

    interactive_check(
        "If w=2 and b=3, what is y when x=5?",
        "13",
        "y = w*x + b = 2*5 + 3 = 13"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Multiple Linear Regression
    # =========================================================================
    print_section("3. Multiple Linear Regression")

    print("""
    Multiple Linear Regression: MULTIPLE input features

    +=========================================================================+
    |                           THE MODEL                                     |
    +=========================================================================+

    y = w1*x1 + w2*x2 + ... + wn*xn + b

    Or in vector notation:

                        y = w^T * x + b

    Where:
    - w = [w1, w2, ..., wn]  (weight vector)
    - x = [x1, x2, ..., xn]  (feature vector)

    +=========================================================================+

    Example: Predicting House Prices

    y = w1*(sqft) + w2*(bedrooms) + w3*(bathrooms) + w4*(age) + b

    Features:                           Weights (learned):
    x1 = square footage                 w1 = +150 (per sqft)
    x2 = number of bedrooms             w2 = +10,000 (per bedroom)
    x3 = number of bathrooms            w3 = +15,000 (per bathroom)
    x4 = age of house                   w4 = -2,000 (per year)
    b = base price                      b = +50,000

    Price = 150*sqft + 10000*bedrooms + 15000*bathrooms - 2000*age + 50000
    """)

    print("""
    Matrix Formulation (for all samples at once):

    +=========================================================================+
    |                    y = X @ w + b                                        |
    +=========================================================================+

    If we have m samples and n features:

    X shape: (m, n)     - Feature matrix
    w shape: (n,)       - Weight vector
    b shape: scalar     - Bias term
    y shape: (m,)       - Predictions

    With bias trick (adding column of 1s to X):

    X_augmented = [1, x1, x2, ..., xn]  for each sample

    Then:  y = X_augmented @ theta

    Where theta = [b, w1, w2, ..., wn]

    +=========================================================================+
    """)

    # Example with matrix formulation
    print("\n    Example: House Price Data")
    print("    " + "-" * 60)

    X_house = np.array([
        [1500, 3, 2, 10],   # sqft, bedrooms, bathrooms, age
        [2000, 4, 2, 5],
        [1200, 2, 1, 20],
        [1800, 3, 2, 15],
        [2500, 4, 3, 2]
    ])

    print("    Features (sqft, beds, baths, age):")
    print(f"    {X_house}")

    print("\n    With bias column (column of 1s prepended):")
    X_augmented = np.column_stack([np.ones(5), X_house])
    print(f"    {X_augmented}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Cost Function - Mean Squared Error
    # =========================================================================
    print_section("4. Cost Function: Mean Squared Error (MSE)")

    print("""
    How do we find the BEST line? We need to measure how BAD a line is!

    +=========================================================================+
    |                        COST FUNCTION                                    |
    +=========================================================================+

    The cost function measures the TOTAL ERROR of our predictions.

    For linear regression, we use Mean Squared Error (MSE):

                            m
                    J(w) = (1/m) * SUM (y_i - y_hat_i)^2
                           i=1

    Where:
    - m = number of samples
    - y_i = actual value for sample i
    - y_hat_i = predicted value for sample i
    - (y_i - y_hat_i) = error (residual) for sample i

    +=========================================================================+
    """)

    print("""
    Why SQUARED error?

    +-----------------------------------------------------------------------+
    | Reason                   | Explanation                                |
    +-----------------------------------------------------------------------+
    | Makes all errors positive| Can't have errors cancel out              |
    | Penalizes large errors   | Error of 10 costs 100, error of 2 costs 4 |
    | Mathematically convenient| Differentiable, convex, nice gradients    |
    +-----------------------------------------------------------------------+

    Visual: Error (Residual) for each point

         y
         ^
         |        * (actual)
         |        |
         |        |<-- Error = y - y_hat
         |        |
         |--------+------/---- (predicted line)
         |              /
         |             /
         +-------------------------> x

    We want to MINIMIZE the sum of squared errors!
    """)

    # Demonstrate MSE calculation
    print("\n    Example: Computing MSE")
    print("    " + "-" * 50)

    y_actual = np.array([5, 10, 15, 20, 25])
    y_predicted = np.array([6, 9, 14, 22, 24])

    errors = y_actual - y_predicted
    squared_errors = errors ** 2
    mse = np.mean(squared_errors)

    print(f"    Actual values:      {y_actual}")
    print(f"    Predicted values:   {y_predicted}")
    print(f"    Errors (residuals): {errors}")
    print(f"    Squared errors:     {squared_errors}")
    print(f"    MSE:                {mse}")
    print(f"\n    Calculation: ({' + '.join(map(str, squared_errors))}) / 5 = {mse}")

    input("\nPress Enter to continue...")

    print("""
    Cost Function as a Surface:

    For simple linear regression, J(w, b) forms a 3D surface:

    J (cost)
    ^
    |\\
    | \\    ____
    |  \\__/    \\__
    |   /        \\__
    |  /  *         \\    <-- We want to find the *
    | /   minimum    \\       (lowest point)
    |/                \\
    +-------------------> w
          (slope)

    For MSE, this surface is CONVEX (bowl-shaped)!
    - Only ONE minimum (global minimum)
    - Any local minimum is the global minimum
    - Makes optimization easier!

    The goal: Find w and b that minimize J(w, b)
    """)

    interactive_check(
        "If actual=10 and predicted=7, what is the squared error?",
        "9",
        "Error = 10-7 = 3, Squared error = 3^2 = 9"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: Normal Equation (Closed-Form Solution)
    # =========================================================================
    print_section("5. Normal Equation: Closed-Form Solution")

    print("""
    Great news! For linear regression, we can solve for the optimal weights
    DIRECTLY using calculus. No iteration needed!

    +=========================================================================+
    |                      NORMAL EQUATION                                    |
    +=========================================================================+

    The optimal weights theta that minimize MSE:

                    theta = (X^T @ X)^(-1) @ X^T @ y

    Where:
    - X is the feature matrix (with bias column of 1s)
    - y is the target vector
    - X^T is the transpose of X
    - ^(-1) means matrix inverse

    +=========================================================================+
    """)

    print("""
    Derivation (optional):

    1. Cost function: J(theta) = (1/2m) * ||X @ theta - y||^2

    2. Take derivative: dJ/d(theta) = (1/m) * X^T @ (X @ theta - y)

    3. Set to zero:     X^T @ X @ theta = X^T @ y

    4. Solve for theta: theta = (X^T @ X)^(-1) @ X^T @ y

    This is the UNIQUE solution that minimizes MSE (when X^T @ X is invertible).
    """)

    print("""
    Pros and Cons of Normal Equation:

    +------------------------+------------------------------------------+
    | Pros                   | Cons                                     |
    +------------------------+------------------------------------------+
    | No learning rate       | Slow for large n (features)              |
    | No iterations          | Matrix inverse is O(n^3)                 |
    | Finds exact solution   | Doesn't scale to huge datasets           |
    | Simple to implement    | Requires X^T @ X to be invertible        |
    +------------------------+------------------------------------------+

    Rule of thumb:
    - n < 10,000 features: Normal equation is fine
    - n > 10,000 features: Use gradient descent instead
    """)

    input("\nPress Enter to continue...")

    # Hands-on implementation
    print("\n    HANDS-ON: Implementing Linear Regression with Normal Equation")
    print("    " + "=" * 60)

    # Generate sample data
    np.random.seed(42)
    m = 100  # samples
    X_raw = np.random.rand(m, 1) * 10  # Feature: values 0-10

    # True relationship: y = 3x + 7 + noise
    true_w = 3
    true_b = 7
    y = true_w * X_raw.flatten() + true_b + np.random.randn(m) * 2

    print(f"\n    Generated {m} samples")
    print(f"    True relationship: y = {true_w}x + {true_b} (with noise)")

    # Add bias column
    X = np.column_stack([np.ones(m), X_raw])
    print(f"\n    X shape (with bias column): {X.shape}")
    print(f"    y shape: {y.shape}")

    # Normal equation
    print("\n    Applying Normal Equation: theta = (X^T @ X)^(-1) @ X^T @ y")
    theta = np.linalg.inv(X.T @ X) @ X.T @ y

    print(f"\n    Learned parameters:")
    print(f"    theta[0] (bias):  {theta[0]:.4f}  (true: {true_b})")
    print(f"    theta[1] (weight): {theta[1]:.4f}  (true: {true_w})")

    # Predictions
    y_pred = X @ theta
    mse = np.mean((y - y_pred) ** 2)
    print(f"\n    Training MSE: {mse:.4f}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Feature Scaling
    # =========================================================================
    print_section("6. Feature Scaling")

    print("""
    When features have very different scales, it can cause problems:
    - Gradient descent converges slowly
    - Some features dominate others
    - Harder to interpret weights

    +=========================================================================+
    |                        FEATURE SCALING                                  |
    +=========================================================================+

    Before scaling:                     After scaling:

    Feature 1 (age): 0-100             Feature 1: 0-1 (or similar)
    Feature 2 (salary): 30000-150000   Feature 2: 0-1 (or similar)

    Both features now on comparable scales!

    +=========================================================================+
    """)

    print("""
    Common Scaling Methods:

    +-----------------------------------------------------------------------+
    |                        MIN-MAX SCALING                                 |
    +-----------------------------------------------------------------------+
    |                                                                        |
    |  Formula:  X_scaled = (X - X_min) / (X_max - X_min)                    |
    |                                                                        |
    |  Result: All values between 0 and 1                                    |
    |                                                                        |
    |  Example:                                                              |
    |  Ages [20, 30, 40, 50, 60] -> [0, 0.25, 0.5, 0.75, 1.0]                |
    |                                                                        |
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    |                    STANDARDIZATION (Z-SCORE)                           |
    +-----------------------------------------------------------------------+
    |                                                                        |
    |  Formula:  X_scaled = (X - mean) / std                                 |
    |                                                                        |
    |  Result: Mean = 0, Standard deviation = 1                              |
    |                                                                        |
    |  Example:                                                              |
    |  Ages [20, 30, 40, 50, 60] -> [-1.41, -0.71, 0, 0.71, 1.41]            |
    |                                                                        |
    +-----------------------------------------------------------------------+
    """)

    # Demonstrate scaling
    print("\n    Example: Feature Scaling")
    print("    " + "-" * 50)

    # Unscaled features
    ages = np.array([20, 30, 40, 50, 60])
    salaries = np.array([30000, 50000, 70000, 90000, 110000])

    print(f"    Original ages:    {ages}")
    print(f"    Original salaries: {salaries}")

    # Min-max scaling
    ages_minmax = (ages - ages.min()) / (ages.max() - ages.min())
    salaries_minmax = (salaries - salaries.min()) / (salaries.max() - salaries.min())

    print(f"\n    Min-Max scaled ages:    {ages_minmax}")
    print(f"    Min-Max scaled salaries: {salaries_minmax}")

    # Standardization
    ages_std = (ages - ages.mean()) / ages.std()
    salaries_std = (salaries - salaries.mean()) / salaries.std()

    print(f"\n    Standardized ages:    {np.round(ages_std, 2)}")
    print(f"    Standardized salaries: {np.round(salaries_std, 2)}")

    print("""

    Important Notes:
    +-----------------------------------------------------------------------+
    | 1. Fit scaler on TRAINING data only!                                  |
    | 2. Apply same transformation to test data (using train stats)         |
    | 3. Store scaling parameters for inference                             |
    +-----------------------------------------------------------------------+

    Code pattern:
    # Fit on training data
    mean = X_train.mean(axis=0)
    std = X_train.std(axis=0)

    # Transform both sets using TRAINING statistics
    X_train_scaled = (X_train - mean) / std
    X_test_scaled = (X_test - mean) / std   # Use train mean/std!
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Evaluation Metrics
    # =========================================================================
    print_section("7. Evaluation Metrics for Regression")

    print("""
    How do we know if our model is good? We need metrics!

    +=========================================================================+
    |                    REGRESSION METRICS                                   |
    +=========================================================================+

    1. MEAN SQUARED ERROR (MSE)
    ---------------------------
                            m
                    MSE = (1/m) * SUM (y_i - y_hat_i)^2
                           i=1

    - Units: Squared units of y (e.g., dollars^2)
    - Lower is better
    - Penalizes large errors heavily

    +=========================================================================+

    2. ROOT MEAN SQUARED ERROR (RMSE)
    ----------------------------------
                    RMSE = sqrt(MSE)

    - Units: Same as y (e.g., dollars)
    - More interpretable than MSE
    - "Average" prediction error

    +=========================================================================+

    3. MEAN ABSOLUTE ERROR (MAE)
    ----------------------------
                            m
                    MAE = (1/m) * SUM |y_i - y_hat_i|
                           i=1

    - Units: Same as y
    - Less sensitive to outliers than MSE
    - Easier to interpret: "On average, predictions are off by MAE"

    +=========================================================================+
    """)

    input("\nPress Enter to continue...")

    print("""
    4. R-SQUARED (Coefficient of Determination)
    -------------------------------------------

                            SS_res
                    R^2 = 1 - ------
                            SS_tot

    Where:
    - SS_res = SUM(y_i - y_hat_i)^2   (residual sum of squares)
    - SS_tot = SUM(y_i - y_mean)^2    (total sum of squares)

    +=========================================================================+
    |                       R^2 INTERPRETATION                                |
    +=========================================================================+
    |                                                                         |
    |  R^2 = 1.0:  Perfect predictions (all variance explained)               |
    |  R^2 = 0.0:  Model predicts the mean (no better than baseline)          |
    |  R^2 < 0.0:  Model worse than predicting mean (very bad!)               |
    |                                                                         |
    |  Interpretation: "Proportion of variance in y explained by the model"   |
    |                                                                         |
    |  R^2 = 0.85 means: Model explains 85% of the variance in y              |
    |                                                                         |
    +=========================================================================+

    Visualization:

         y
         ^
         |  SS_tot = variance from mean
         |  +----+                    *
         |  |    |                 *
         |  |    |              *    <- Predictions
         |  v    v           *
         |  - - - - - - - - - - - <- Mean of y
         |           *
         |        *    SS_res = unexplained variance
         |     *
         +-------------------------> x

    R^2 = 1 - (unexplained variance / total variance)
    """)

    # Calculate all metrics
    print("\n    Example: Computing All Metrics")
    print("    " + "-" * 50)

    y_actual = np.array([100, 150, 200, 250, 300])
    y_predicted = np.array([110, 140, 210, 260, 290])

    # MSE
    mse = np.mean((y_actual - y_predicted) ** 2)

    # RMSE
    rmse = np.sqrt(mse)

    # MAE
    mae = np.mean(np.abs(y_actual - y_predicted))

    # R^2
    ss_res = np.sum((y_actual - y_predicted) ** 2)
    ss_tot = np.sum((y_actual - y_actual.mean()) ** 2)
    r2 = 1 - (ss_res / ss_tot)

    print(f"    Actual:    {y_actual}")
    print(f"    Predicted: {y_predicted}")
    print(f"\n    MSE:  {mse:.2f}")
    print(f"    RMSE: {rmse:.2f}  (on average, predictions off by ~{rmse:.0f} units)")
    print(f"    MAE:  {mae:.2f}  (average absolute error is {mae:.0f} units)")
    print(f"    R^2:  {r2:.4f}  (model explains {r2*100:.1f}% of variance)")

    interactive_check(
        "If R^2 = 0.95, what percentage of variance does the model explain?",
        "95",
        "R^2 represents the proportion of variance explained, so 0.95 = 95%"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Complete Implementation
    # =========================================================================
    print_section("8. Complete Implementation: Linear Regression from Scratch")

    print("""
    Let's build a complete LinearRegression class using NumPy!

    Our implementation will include:
    - fit(): Train the model using normal equation
    - predict(): Make predictions on new data
    - score(): Calculate R^2
    - Feature scaling option
    """)

    print("""
    +=========================================================================+
    |                     LINEAR REGRESSION CLASS                             |
    +=========================================================================+

    class LinearRegression:

        def __init__(self, scale_features=False):
            self.theta = None
            self.scale_features = scale_features
            self.mean = None
            self.std = None

        def fit(self, X, y):
            # Add bias column
            X_b = self._add_bias(X)

            # Optional: scale features
            if self.scale_features:
                X_b[:, 1:] = self._scale(X_b[:, 1:], fit=True)

            # Normal equation
            self.theta = np.linalg.inv(X_b.T @ X_b) @ X_b.T @ y
            return self

        def predict(self, X):
            X_b = self._add_bias(X)
            if self.scale_features:
                X_b[:, 1:] = self._scale(X_b[:, 1:], fit=False)
            return X_b @ self.theta

        def score(self, X, y):
            y_pred = self.predict(X)
            ss_res = np.sum((y - y_pred) ** 2)
            ss_tot = np.sum((y - y.mean()) ** 2)
            return 1 - (ss_res / ss_tot)

        def _add_bias(self, X):
            return np.column_stack([np.ones(len(X)), X])

        def _scale(self, X, fit=True):
            if fit:
                self.mean = X.mean(axis=0)
                self.std = X.std(axis=0)
            return (X - self.mean) / self.std

    +=========================================================================+
    """)

    input("\nPress Enter to see it in action...")

    # Actual implementation
    class LinearRegression:
        def __init__(self, scale_features=False):
            self.theta = None
            self.scale_features = scale_features
            self.mean = None
            self.std = None

        def fit(self, X, y):
            X_b = self._add_bias(X.copy())
            if self.scale_features and X.shape[1] > 0:
                X_b[:, 1:] = self._scale(X_b[:, 1:], fit=True)
            self.theta = np.linalg.inv(X_b.T @ X_b) @ X_b.T @ y
            return self

        def predict(self, X):
            X_b = self._add_bias(X.copy())
            if self.scale_features and X.shape[1] > 0:
                X_b[:, 1:] = self._scale(X_b[:, 1:], fit=False)
            return X_b @ self.theta

        def score(self, X, y):
            y_pred = self.predict(X)
            ss_res = np.sum((y - y_pred) ** 2)
            ss_tot = np.sum((y - y.mean()) ** 2)
            return 1 - (ss_res / ss_tot)

        def _add_bias(self, X):
            if X.ndim == 1:
                X = X.reshape(-1, 1)
            return np.column_stack([np.ones(len(X)), X])

        def _scale(self, X, fit=True):
            if fit:
                self.mean = X.mean(axis=0)
                self.std = X.std(axis=0)
                self.std[self.std == 0] = 1  # Avoid division by zero
            return (X - self.mean) / self.std

    # Demo with synthetic data
    print("\n    Demo: Training Linear Regression")
    print("    " + "-" * 50)

    # Generate data: y = 2*x1 + 3*x2 + 5 + noise
    np.random.seed(42)
    m = 200

    X_train = np.random.rand(m, 2) * 10  # 2 features
    y_train = 2*X_train[:, 0] + 3*X_train[:, 1] + 5 + np.random.randn(m) * 2

    X_test = np.random.rand(50, 2) * 10
    y_test = 2*X_test[:, 0] + 3*X_test[:, 1] + 5 + np.random.randn(50) * 2

    print(f"    Training samples: {len(X_train)}")
    print(f"    Test samples: {len(X_test)}")
    print(f"    Features: {X_train.shape[1]}")
    print(f"    True relationship: y = 2*x1 + 3*x2 + 5")

    # Train model
    model = LinearRegression()
    model.fit(X_train, y_train)

    print(f"\n    Learned parameters:")
    print(f"    theta[0] (bias): {model.theta[0]:.4f} (true: 5)")
    print(f"    theta[1] (w1):   {model.theta[1]:.4f} (true: 2)")
    print(f"    theta[2] (w2):   {model.theta[2]:.4f} (true: 3)")

    # Evaluate
    train_r2 = model.score(X_train, y_train)
    test_r2 = model.score(X_test, y_test)

    y_pred = model.predict(X_test)
    test_mse = np.mean((y_test - y_pred) ** 2)
    test_rmse = np.sqrt(test_mse)
    test_mae = np.mean(np.abs(y_test - y_pred))

    print(f"\n    Performance:")
    print(f"    Training R^2: {train_r2:.4f}")
    print(f"    Test R^2:     {test_r2:.4f}")
    print(f"    Test MSE:     {test_mse:.4f}")
    print(f"    Test RMSE:    {test_rmse:.4f}")
    print(f"    Test MAE:     {test_mae:.4f}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Interpreting Results
    # =========================================================================
    print_section("9. Interpreting the Results")

    print("""
    Once you have trained a linear regression model, you can interpret it!

    +=========================================================================+
    |                    WEIGHT INTERPRETATION                                |
    +=========================================================================+

    For: y = w1*x1 + w2*x2 + ... + wn*xn + b

    Each weight wi tells you:
    "For every 1-unit increase in xi (holding others constant),
     y changes by wi units"

    Example (House Prices):
    y = 150*sqft + 10000*bedrooms - 2000*age + 50000

    Interpretations:
    - Each additional sqft adds $150 to price
    - Each additional bedroom adds $10,000 to price
    - Each year of age decreases price by $2,000
    - Base price is $50,000

    +=========================================================================+
    """)

    print("""
    Cautions:

    +-----------------------------------------------------------------------+
    | 1. Correlation != Causation                                           |
    |    Weight shows association, not that changing x CAUSES y to change   |
    +-----------------------------------------------------------------------+
    | 2. Feature Scaling Affects Weights                                    |
    |    If features are scaled, weights are on different scales            |
    |    For comparable weights, standardize features first                 |
    +-----------------------------------------------------------------------+
    | 3. Multicollinearity                                                  |
    |    If features are correlated, weights become unstable                |
    |    Hard to interpret individual feature effects                       |
    +-----------------------------------------------------------------------+
    """)

    # Show weight comparison with scaled features
    print("\n    Example: Effect of Scaling on Weights")
    print("    " + "-" * 50)

    model_unscaled = LinearRegression(scale_features=False)
    model_scaled = LinearRegression(scale_features=True)

    model_unscaled.fit(X_train, y_train)
    model_scaled.fit(X_train, y_train)

    print(f"    Without scaling:")
    print(f"      w1 = {model_unscaled.theta[1]:.4f}")
    print(f"      w2 = {model_unscaled.theta[2]:.4f}")

    print(f"\n    With scaling:")
    print(f"      w1 = {model_scaled.theta[1]:.4f}")
    print(f"      w2 = {model_scaled.theta[2]:.4f}")

    print("""
    Note: With scaled features, weights show relative importance
    (larger absolute weight = more important feature)
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: When Linear Regression Fails
    # =========================================================================
    print_section("10. When Linear Regression Fails")

    print("""
    Linear regression has limitations. It fails when:

    +=========================================================================+
    |                    NON-LINEAR RELATIONSHIPS                             |
    +=========================================================================+

    True relationship: y = x^2

         y                              y
         ^     * *                      ^     * *
         |    *   *                     |    *   *   <- Actual data
         |   *     *                    |   *     *
         |  *       *                   |  *       *
         | *         *                  |   --------   <- Linear fit (bad!)
         |*           *                 |
         +-------------->               +-------------->
               x                              x

    Solution: Add polynomial features (x^2, x^3, etc.) or use non-linear models

    +=========================================================================+
    |                           OUTLIERS                                      |
    +=========================================================================+

         y
         ^
         |                    * <- Outlier pulls the line!
         |                  /
         |  * * * * * *   /
         |           /
         |         /
         +-------------------------->
                 x

    Solution: Use robust regression, remove outliers, or use MAE instead of MSE

    +=========================================================================+
    |                    MULTICOLLINEARITY                                    |
    +=========================================================================+

    When features are highly correlated:
    - X^T @ X becomes nearly singular (hard to invert)
    - Weights become unstable (change a lot with small data changes)
    - Hard to interpret individual feature effects

    Solution: Remove correlated features, use regularization (Ridge/Lasso)

    +=========================================================================+
    """)

    print("""
    Quick diagnostic checklist:

    [ ] Check for linear relationship (scatter plots)
    [ ] Check residuals are random (residual plot)
    [ ] Check for outliers
    [ ] Check feature correlations
    [ ] Compare train vs test R^2 (similar = good generalization)
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. LINEAR REGRESSION MODEL:
       * Simple: y = w*x + b
       * Multiple: y = w1*x1 + w2*x2 + ... + wn*xn + b
       * Matrix form: y = X @ theta

    2. COST FUNCTION (MSE):
       * MSE = (1/m) * sum((y - y_hat)^2)
       * Measures average squared prediction error
       * We minimize this to find best weights

    3. NORMAL EQUATION:
       * theta = (X^T @ X)^(-1) @ X^T @ y
       * Closed-form solution (no iteration)
       * Works well for moderate-sized datasets

    4. FEATURE SCALING:
       * Standardization: (X - mean) / std
       * Min-Max: (X - min) / (max - min)
       * Fit on training data, apply to both train and test

    5. EVALUATION METRICS:
       * MSE: Mean Squared Error
       * RMSE: Root Mean Squared Error (same units as y)
       * MAE: Mean Absolute Error (robust to outliers)
       * R^2: Proportion of variance explained (0-1 for good models)

    6. INTERPRETATION:
       * Weights show effect of each feature
       * Positive weight = positive effect on y
       * Larger absolute weight = larger effect

    Key NumPy Functions:
    * np.column_stack() - add columns
    * np.linalg.inv() - matrix inverse
    * @ operator - matrix multiplication
    * np.mean(), np.sqrt(), np.abs()

    Next Steps:
    -> Complete exercises/02_linear_regression_exercises.py
    -> Move on to Lesson 3: Gradient Descent
    """)

    print("\n" + "=" * 70)
    print("  Congratulations! You've completed ML Basics Lesson 2!")
    print("=" * 70)

if __name__ == "__main__":
    main()
