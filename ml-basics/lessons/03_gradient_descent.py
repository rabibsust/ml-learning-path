#!/usr/bin/env python3
"""
=============================================================================
ML BASICS - LESSON 3: Gradient Descent
=============================================================================
Interactive lesson covering gradient descent optimization for machine learning.

Run this file: python 03_gradient_descent.py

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
    print_section("ML BASICS LESSON 3: Gradient Descent")

    print("""
    Welcome to Gradient Descent!

    Gradient descent is the workhorse of machine learning optimization.
    It's how neural networks learn, and understanding it is essential.

    In this lesson, you'll learn:
    * The gradient descent algorithm
    * Learning rate effects
    * Batch vs stochastic vs mini-batch gradient descent
    * Momentum optimization
    * Convergence criteria
    * Implementing gradient descent for linear regression

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: The Optimization Problem
    # =========================================================================
    print_section("1. The Optimization Problem")

    print("""
    In machine learning, we need to find parameters that MINIMIZE a cost function.

    +=========================================================================+
    |                       THE GOAL                                          |
    +=========================================================================+

    Find: theta* = argmin J(theta)
                   theta

    Where:
    - theta: Model parameters (weights and biases)
    - J(theta): Cost function (measures how bad our model is)
    - theta*: Optimal parameters that minimize the cost

    +=========================================================================+

    For linear regression: J(theta) = (1/2m) * sum((X @ theta - y)^2)

    Visualization (1D case):

    J(theta)  (Cost)
       ^
       |  \\             /
       |   \\           /
       |    \\         /
       |     \\       /
       |      \\     /
       |       \\___/    <-- We want to find this minimum!
       |         *
       +-------------------> theta

    How do we find the minimum?
    - Option 1: Normal equation (closed-form, but limited to linear regression)
    - Option 2: GRADIENT DESCENT (iterative, works for any differentiable function)
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: Gradient Descent Intuition
    # =========================================================================
    print_section("2. Gradient Descent Intuition")

    print("""
    Imagine you're blindfolded on a hilly terrain and want to reach the lowest point.

    +=========================================================================+
    |                    THE BLINDFOLDED HIKER ANALOGY                        |
    +=========================================================================+

    Strategy:
    1. Feel the slope under your feet (compute gradient)
    2. Take a step in the DOWNHILL direction (negative gradient)
    3. Repeat until you reach a flat area (minimum)

         ^
        /|\\    You are here
       / | \\       *
      /  |  \\     /|\\
     /   |   \\   / | \\    Which way is down?
    /    |    \\ /  |  \\   -> Follow the slope!
   /     |     X   |   \\
  /      |    /*\\  |    \\
 /       |   /   \\ |     \\
         |  /     \\|      \\
         +---------*---------> theta
                   ^
               Minimum (goal)

    +=========================================================================+
    """)

    print("""
    Key Concepts:

    +-----------------------------------------------------------------------+
    | Gradient                                                               |
    +-----------------------------------------------------------------------+
    | - The gradient is the SLOPE of the cost function                       |
    | - It points in the direction of STEEPEST INCREASE                      |
    | - We move in the OPPOSITE direction (negative gradient) to decrease    |
    |                                                                        |
    | Mathematical: gradient = dJ/d(theta)  (derivative of cost w.r.t. theta)|
    +-----------------------------------------------------------------------+

    +-----------------------------------------------------------------------+
    | Learning Rate (alpha)                                                  |
    +-----------------------------------------------------------------------+
    | - Controls how big each step is                                        |
    | - Too small: Slow convergence                                          |
    | - Too large: Might overshoot and diverge                               |
    | - Typically: 0.001, 0.01, 0.1                                          |
    +-----------------------------------------------------------------------+
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: The Algorithm
    # =========================================================================
    print_section("3. The Gradient Descent Algorithm")

    print("""
    +=========================================================================+
    |                  GRADIENT DESCENT ALGORITHM                             |
    +=========================================================================+

    Initialize: theta (random or zeros)

    Repeat until convergence:
        gradient = compute_gradient(theta)
        theta = theta - alpha * gradient

    Where:
    - alpha: Learning rate (step size)
    - gradient: Derivative of cost function with respect to theta

    +=========================================================================+

    Update Rule:

                theta_new = theta_old - alpha * (dJ/d_theta)

                             ^
                             |
                        Learning rate
                       (how big a step)

    +=========================================================================+
    """)

    print("""
    For Linear Regression:

    Cost function: J(theta) = (1/2m) * sum((h(x) - y)^2)
                            = (1/2m) * sum((X @ theta - y)^2)

    Gradient:      dJ/d_theta = (1/m) * X^T @ (X @ theta - y)

    Update:        theta = theta - alpha * (1/m) * X^T @ (X @ theta - y)
    """)

    print("""
    Pseudocode:

    def gradient_descent(X, y, alpha, n_iterations):
        m = len(y)
        theta = np.zeros(X.shape[1])  # Initialize

        for i in range(n_iterations):
            predictions = X @ theta
            errors = predictions - y
            gradient = (1/m) * X.T @ errors
            theta = theta - alpha * gradient

        return theta
    """)

    interactive_check(
        "If the gradient is positive, should theta increase or decrease to reduce cost?",
        "decrease",
        "We subtract alpha * gradient. Positive gradient means we should decrease theta."
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Learning Rate Effects
    # =========================================================================
    print_section("4. Learning Rate Effects")

    print("""
    The learning rate (alpha) is a CRITICAL hyperparameter!

    +=========================================================================+
    |                 LEARNING RATE TOO SMALL                                 |
    +=========================================================================+

    J(cost)
       ^
       |  \\
       |   \\
       |    *-*-*-*-*-*-*-*-*-*-*-*-*  <- Tiny steps, slow convergence
       |                           \\
       |                            \\___
       +---------------------------------> iterations

    Problem: Takes forever to converge!
    Symptoms: Cost decreases very slowly

    +=========================================================================+

    +=========================================================================+
    |                 LEARNING RATE TOO LARGE                                 |
    +=========================================================================+

    J(cost)
       ^                          <- Overshooting!
       |     *           *
       |    / \\         / \\
       |   /   \\       /   \\      Diverging!
       |  /     \\     /     *
       | /       \\   /
       |/         \\ /
       *           *
       +---------------------------------> iterations

    Problem: Overshoots minimum, may diverge!
    Symptoms: Cost oscillates or increases

    +=========================================================================+

    +=========================================================================+
    |                  LEARNING RATE JUST RIGHT                               |
    +=========================================================================+

    J(cost)
       ^
       |  \\
       |   *
       |    \\
       |     *
       |      \\
       |       *--*--*--*_______     <- Good convergence
       +---------------------------------> iterations

    Goal: Fast convergence without overshooting

    +=========================================================================+
    """)

    # Demonstrate learning rate effects
    print("\n    Demo: Learning Rate Effects on Convergence")
    print("    " + "-" * 50)

    np.random.seed(42)

    # Simple 1D example
    def cost_function(theta):
        return (theta - 3) ** 2  # Minimum at theta = 3

    def gradient(theta):
        return 2 * (theta - 3)

    def run_gradient_descent(alpha, n_iter=20, start=10):
        theta = start
        history = [theta]
        for _ in range(n_iter):
            theta = theta - alpha * gradient(theta)
            history.append(theta)
        return history

    print("\n    Target: Find theta that minimizes J(theta) = (theta - 3)^2")
    print("    Optimal theta = 3")
    print("\n    Starting at theta = 10\n")

    # Too small
    history_small = run_gradient_descent(0.01)
    print(f"    alpha = 0.01 (too small):")
    print(f"      Final theta: {history_small[-1]:.4f}")
    print(f"      After 20 iterations: still far from 3")

    # Too large
    history_large = run_gradient_descent(1.1)
    print(f"\n    alpha = 1.1 (too large):")
    print(f"      Final theta: {history_large[-1]:.4f}")
    print(f"      Oscillating/diverging!")

    # Just right
    history_good = run_gradient_descent(0.3)
    print(f"\n    alpha = 0.3 (good):")
    print(f"      Final theta: {history_good[-1]:.4f}")
    print(f"      Converged nicely to ~3")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: Batch Gradient Descent
    # =========================================================================
    print_section("5. Batch Gradient Descent")

    print("""
    BATCH Gradient Descent uses ALL training samples for each update.

    +=========================================================================+
    |                    BATCH GRADIENT DESCENT                               |
    +=========================================================================+

    for each iteration:
        gradient = (1/m) * X^T @ (X @ theta - y)   # Use ALL m samples
        theta = theta - alpha * gradient

    +=========================================================================+

    Visualization:

    Full Dataset (m samples)
    +--------------------------------------------+
    | Sample 1  | Sample 2  | ... | Sample m     |
    +--------------------------------------------+
                          |
                          v
              Compute gradient using ALL
                          |
                          v
              Single update to theta


    Characteristics:
    +-----------------------------------------------------------------------+
    | Pros                              | Cons                              |
    +-----------------------------------------------------------------------+
    | - Stable convergence              | - Slow for large datasets         |
    | - Smooth cost decrease            | - Must load all data in memory    |
    | - Guaranteed to find minimum      | - Can't learn on the fly          |
    |   (for convex functions)          | - Wastes computation on similar   |
    |                                   |   samples                         |
    +-----------------------------------------------------------------------+

    Best for:
    - Small to medium datasets (< 100,000 samples)
    - When stability is more important than speed
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Stochastic Gradient Descent
    # =========================================================================
    print_section("6. Stochastic Gradient Descent (SGD)")

    print("""
    STOCHASTIC Gradient Descent uses ONE random sample per update.

    +=========================================================================+
    |                  STOCHASTIC GRADIENT DESCENT                            |
    +=========================================================================+

    for each iteration:
        Pick random sample (x_i, y_i)
        gradient = x_i * (x_i @ theta - y_i)   # Use ONLY 1 sample
        theta = theta - alpha * gradient

    +=========================================================================+

    Visualization:

    Full Dataset (m samples)
    +--------------------------------------------+
    | Sample 1  | Sample 2  | ... | Sample m     |
    +--------------------------------------------+
         ^
         |
    Pick ONE random sample
         |
         v
    Compute gradient using ONLY this sample
         |
         v
    Update theta


    Characteristics:
    +-----------------------------------------------------------------------+
    | Pros                              | Cons                              |
    +-----------------------------------------------------------------------+
    | - Very fast updates               | - Noisy/erratic convergence       |
    | - Can handle huge datasets        | - May never fully converge        |
    | - Can escape local minima         | - Requires learning rate schedule |
    | - Online learning possible        | - High variance in updates        |
    +-----------------------------------------------------------------------+
    """)

    print("""
    Convergence Comparison:

    Batch GD:                        Stochastic GD:

    J(cost)                          J(cost)
       ^                                ^
       |\\                               |\\
       | \\                              | *
       |  \\                             |* *
       |   \\                            |   *
       |    \\                           | *  *
       |     \\__                        |*  * *__
       |        \\___                    |  *    \\___
       +---------------->               +---------------->
         iterations                       iterations

    Smooth descent                   Noisy but fast on average
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Mini-Batch Gradient Descent
    # =========================================================================
    print_section("7. Mini-Batch Gradient Descent")

    print("""
    MINI-BATCH Gradient Descent: The best of both worlds!

    Uses a SUBSET (mini-batch) of samples for each update.

    +=========================================================================+
    |                  MINI-BATCH GRADIENT DESCENT                            |
    +=========================================================================+

    batch_size = 32  # Typical: 16, 32, 64, 128, 256

    for each iteration:
        Pick random mini-batch of batch_size samples
        gradient = (1/batch_size) * X_batch^T @ (X_batch @ theta - y_batch)
        theta = theta - alpha * gradient

    +=========================================================================+

    Visualization:

    Full Dataset (m samples)
    +--------------------------------------------+
    | Sample 1  | Sample 2  | ... | Sample m     |
    +--------------------------------------------+
           \\          /
            \\        /
    Pick mini-batch (e.g., 32 samples)
             \\      /
              \\    /
               \\  /
    +------------------+
    | Mini-batch (32)  |
    +------------------+
            |
            v
    Compute gradient using mini-batch
            |
            v
    Update theta
    """)

    print("""
    Comparison:

    +------------------+------------+-------------+--------------+
    | Method           | Batch Size | Updates/    | Memory       |
    |                  |            | Epoch       |              |
    +------------------+------------+-------------+--------------+
    | Batch GD         | m (all)    | 1           | High         |
    | Stochastic GD    | 1          | m           | Low          |
    | Mini-Batch GD    | 32-256     | m/batch_size| Medium       |
    +------------------+------------+-------------+--------------+

    Epoch = One pass through entire dataset

    Mini-Batch Advantages:
    +-----------------------------------------------------------------------+
    | - Vectorized operations (fast on GPU)                                 |
    | - More stable than SGD, faster than Batch GD                          |
    | - Good balance of speed and stability                                 |
    | - The standard choice in deep learning                                |
    +-----------------------------------------------------------------------+

    Typical batch sizes:
    - 32: Good default
    - 64, 128, 256: Larger batches, more stable
    - Larger batches benefit more from GPU parallelism
    """)

    interactive_check(
        "Which method uses ALL samples per update: batch, stochastic, or mini-batch?",
        "batch",
        "Batch GD uses the entire dataset for each gradient computation"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Momentum
    # =========================================================================
    print_section("8. Momentum Optimization")

    print("""
    Problem with vanilla gradient descent:

    +=========================================================================+
    |                    THE NARROW VALLEY PROBLEM                            |
    +=========================================================================+

    When the cost surface is elongated (different scales in different directions):

                    Steep in one direction
                          |
         +----------------v----------------+
         |                                 |
         |   \\                         /   |
         |    \\                       /    | <- Shallow in
         |     \\                     /     |    other direction
         |      \\        *         /       |
         |       \\      /|\\      /        |
         |        \\    / | \\    /         |
         |         \\--/  |  \\--/          |
         |               |                 |
         +---------------|-----------------+
                         v
                   Path oscillates!

    Gradient descent oscillates back and forth, making slow progress.

    +=========================================================================+
    """)

    print("""
    Solution: MOMENTUM

    +=========================================================================+
    |                        MOMENTUM                                         |
    +=========================================================================+

    Idea: Add a "velocity" term that accumulates past gradients.
    Like a ball rolling downhill - it builds up speed!

    Algorithm:

    v = 0  # Initialize velocity
    beta = 0.9  # Momentum coefficient

    for each iteration:
        gradient = compute_gradient(theta)
        v = beta * v + (1 - beta) * gradient   # Update velocity
        theta = theta - alpha * v              # Update parameters

    Or equivalently:
        v = beta * v + gradient
        theta = theta - alpha * v

    +=========================================================================+

    beta (momentum coefficient):
    - beta = 0: No momentum (vanilla GD)
    - beta = 0.9: Typical value (uses 90% of previous velocity)
    - beta = 0.99: High momentum (very smooth, might overshoot)
    """)

    print("""
    Visualization of Momentum Effect:

    Without Momentum:                With Momentum:

         +----------+                    +----------+
         |          |                    |          |
         | \\      / |                    |  \\    /  |
         |  \\    /  |                    |   \\  /   |
         |   \\  /   |    vs              |    \\/    |
         |    \\/    |                    |    /\\    |
         |    /\\    |                    |   /  \\   |
         |   /  \\   |                    |  /    \\  |
         +----------+                    +----------+

    Oscillates back & forth          Smooth, direct path to minimum

    Momentum dampens oscillations and accelerates in consistent directions!
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Convergence Criteria
    # =========================================================================
    print_section("9. Convergence Criteria")

    print("""
    When should we stop iterating?

    +=========================================================================+
    |                      STOPPING CRITERIA                                  |
    +=========================================================================+

    1. MAXIMUM ITERATIONS
    ---------------------
    Stop after a fixed number of iterations.

    if iteration >= max_iterations:
        stop

    Pros: Simple, predictable runtime
    Cons: May stop too early or too late


    2. COST THRESHOLD
    -----------------
    Stop when cost falls below a threshold.

    if J(theta) < epsilon:
        stop

    Pros: Guarantees minimum quality
    Cons: Threshold may be hard to set


    3. COST CHANGE (RECOMMENDED)
    ----------------------------
    Stop when cost stops decreasing significantly.

    if |J_new - J_old| < epsilon:
        stop

    Or: if |J_new - J_old| / J_old < epsilon:   # Relative change
        stop

    Pros: Adapts to problem, stops when converged
    Cons: May stop at plateau (not minimum)


    4. GRADIENT MAGNITUDE
    ---------------------
    Stop when gradient is nearly zero.

    if ||gradient|| < epsilon:
        stop

    Pros: Directly measures "flatness"
    Cons: Can be zero at saddle points too

    +=========================================================================+
    """)

    print("""
    Practical Tips:

    +-----------------------------------------------------------------------+
    | 1. Use MULTIPLE criteria together                                     |
    |    - Max iterations as safety limit                                   |
    |    - Cost change as primary criterion                                 |
    +-----------------------------------------------------------------------+
    | 2. Monitor training curve                                             |
    |    - Plot cost vs iteration                                           |
    |    - Look for plateau or divergence                                   |
    +-----------------------------------------------------------------------+
    | 3. Typical values                                                     |
    |    - Max iterations: 1000-10000                                       |
    |    - Epsilon: 1e-6 to 1e-8                                            |
    +-----------------------------------------------------------------------+
    | 4. Early stopping for validation                                      |
    |    - Stop when validation cost starts increasing                      |
    |    - Prevents overfitting                                             |
    +-----------------------------------------------------------------------+

    Example convergence check:

    def is_converged(cost_history, patience=10, min_delta=1e-6):
        if len(cost_history) < patience:
            return False
        recent = cost_history[-patience:]
        return max(recent) - min(recent) < min_delta
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Implementation
    # =========================================================================
    print_section("10. Complete Implementation: Gradient Descent for Linear Regression")

    print("""
    Let's implement gradient descent with all the features we learned!

    Our implementation will include:
    - Batch, stochastic, and mini-batch variants
    - Momentum optimization
    - Convergence checking
    - Cost history tracking
    """)

    input("\nPress Enter to see the implementation...")

    print("""
    +=========================================================================+
    |                 GRADIENT DESCENT IMPLEMENTATION                         |
    +=========================================================================+

    class GradientDescentLinearRegression:

        def __init__(self, learning_rate=0.01, n_iterations=1000,
                     batch_size=None, momentum=0.0, tol=1e-6):
            self.lr = learning_rate
            self.n_iter = n_iterations
            self.batch_size = batch_size  # None = batch GD
            self.momentum = momentum
            self.tol = tol
            self.theta = None
            self.cost_history = []

        def fit(self, X, y):
            m, n = X.shape
            self.theta = np.zeros(n)
            velocity = np.zeros(n)

            for i in range(self.n_iter):
                # Get batch
                if self.batch_size is None:  # Batch GD
                    X_batch, y_batch = X, y
                elif self.batch_size == 1:   # SGD
                    idx = np.random.randint(m)
                    X_batch = X[idx:idx+1]
                    y_batch = y[idx:idx+1]
                else:                        # Mini-batch
                    indices = np.random.choice(m, self.batch_size)
                    X_batch, y_batch = X[indices], y[indices]

                # Compute gradient
                predictions = X_batch @ self.theta
                errors = predictions - y_batch
                gradient = (1/len(y_batch)) * X_batch.T @ errors

                # Apply momentum
                velocity = self.momentum * velocity + gradient
                self.theta = self.theta - self.lr * velocity

                # Track cost
                cost = np.mean((X @ self.theta - y) ** 2) / 2
                self.cost_history.append(cost)

                # Check convergence
                if len(self.cost_history) > 1:
                    if abs(self.cost_history[-1] - self.cost_history[-2]) < self.tol:
                        break

            return self

        def predict(self, X):
            return X @ self.theta

    +=========================================================================+
    """)

    input("\nPress Enter to see it in action...")

    # Actual implementation
    class GradientDescentLinearRegression:
        def __init__(self, learning_rate=0.01, n_iterations=1000,
                     batch_size=None, momentum=0.0, tol=1e-6):
            self.lr = learning_rate
            self.n_iter = n_iterations
            self.batch_size = batch_size
            self.momentum = momentum
            self.tol = tol
            self.theta = None
            self.cost_history = []

        def fit(self, X, y):
            m, n = X.shape
            self.theta = np.zeros(n)
            velocity = np.zeros(n)
            self.cost_history = []

            for i in range(self.n_iter):
                if self.batch_size is None:
                    X_batch, y_batch = X, y
                elif self.batch_size == 1:
                    idx = np.random.randint(m)
                    X_batch = X[idx:idx+1]
                    y_batch = y[idx:idx+1]
                else:
                    indices = np.random.choice(m, self.batch_size, replace=False)
                    X_batch, y_batch = X[indices], y[indices]

                predictions = X_batch @ self.theta
                errors = predictions - y_batch
                gradient = (1/len(y_batch)) * X_batch.T @ errors

                velocity = self.momentum * velocity + gradient
                self.theta = self.theta - self.lr * velocity

                cost = np.mean((X @ self.theta - y) ** 2) / 2
                self.cost_history.append(cost)

                if len(self.cost_history) > 1:
                    if abs(self.cost_history[-1] - self.cost_history[-2]) < self.tol:
                        break

            return self

        def predict(self, X):
            return X @ self.theta

        def score(self, X, y):
            y_pred = self.predict(X)
            ss_res = np.sum((y - y_pred) ** 2)
            ss_tot = np.sum((y - y.mean()) ** 2)
            return 1 - (ss_res / ss_tot)

    # Generate data
    np.random.seed(42)
    m = 500
    X_raw = np.random.rand(m, 2) * 10
    X = np.column_stack([np.ones(m), X_raw])  # Add bias column
    y = 5 + 2*X_raw[:, 0] + 3*X_raw[:, 1] + np.random.randn(m) * 2

    # Normalize features (important for GD!)
    X_normalized = X.copy()
    X_normalized[:, 1:] = (X[:, 1:] - X[:, 1:].mean(axis=0)) / X[:, 1:].std(axis=0)

    print("\n    Demo: Comparing Gradient Descent Variants")
    print("    " + "-" * 60)
    print(f"\n    Dataset: {m} samples, 2 features")
    print(f"    True parameters: b=5, w1=2, w2=3")

    # Batch GD
    print("\n    1. BATCH Gradient Descent:")
    model_batch = GradientDescentLinearRegression(
        learning_rate=0.1, n_iterations=500, batch_size=None
    )
    model_batch.fit(X_normalized, y)
    print(f"       Iterations: {len(model_batch.cost_history)}")
    print(f"       Final cost: {model_batch.cost_history[-1]:.4f}")
    print(f"       R^2 score:  {model_batch.score(X_normalized, y):.4f}")

    # Mini-Batch GD
    print("\n    2. MINI-BATCH Gradient Descent (batch_size=32):")
    model_minibatch = GradientDescentLinearRegression(
        learning_rate=0.1, n_iterations=500, batch_size=32
    )
    model_minibatch.fit(X_normalized, y)
    print(f"       Iterations: {len(model_minibatch.cost_history)}")
    print(f"       Final cost: {model_minibatch.cost_history[-1]:.4f}")
    print(f"       R^2 score:  {model_minibatch.score(X_normalized, y):.4f}")

    # SGD
    print("\n    3. STOCHASTIC Gradient Descent (batch_size=1):")
    model_sgd = GradientDescentLinearRegression(
        learning_rate=0.01, n_iterations=500, batch_size=1
    )
    model_sgd.fit(X_normalized, y)
    print(f"       Iterations: {len(model_sgd.cost_history)}")
    print(f"       Final cost: {model_sgd.cost_history[-1]:.4f}")
    print(f"       R^2 score:  {model_sgd.score(X_normalized, y):.4f}")

    # With Momentum
    print("\n    4. Mini-Batch with MOMENTUM (beta=0.9):")
    model_momentum = GradientDescentLinearRegression(
        learning_rate=0.1, n_iterations=500, batch_size=32, momentum=0.9
    )
    model_momentum.fit(X_normalized, y)
    print(f"       Iterations: {len(model_momentum.cost_history)}")
    print(f"       Final cost: {model_momentum.cost_history[-1]:.4f}")
    print(f"       R^2 score:  {model_momentum.score(X_normalized, y):.4f}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 11: Visualizing Convergence
    # =========================================================================
    print_section("11. Visualizing Convergence")

    print("""
    Let's see how the cost decreases over iterations for each method.

    ASCII Visualization of Cost vs Iteration:

    Cost
    |
    |*  <- Batch GD
    |*
    | *
    |  *
    |   **
    |     ***
    |        ******_________   <- Smooth convergence
    +--------------------------------> Iteration


    Cost
    |
    |** <- SGD
    |  *  *
    | *  * *
    |*      * *
    |  *  *    * *
    |     * *     * * * _____   <- Noisy convergence
    +--------------------------------> Iteration


    Cost
    |
    |*  <- Mini-Batch
    | *
    |  *  *
    |   *  *
    |      * *
    |         ****_____   <- Balance of speed and stability
    +--------------------------------> Iteration
    """)

    # Show actual convergence data
    print("\n    Actual Cost History (first 10 iterations):")
    print("    " + "-" * 60)
    print(f"    {'Iter':<6} {'Batch':<12} {'Mini-Batch':<12} {'SGD':<12}")
    print("    " + "-" * 60)

    for i in range(min(10, len(model_batch.cost_history))):
        batch_cost = model_batch.cost_history[i] if i < len(model_batch.cost_history) else "N/A"
        mini_cost = model_minibatch.cost_history[i] if i < len(model_minibatch.cost_history) else "N/A"
        sgd_cost = model_sgd.cost_history[i] if i < len(model_sgd.cost_history) else "N/A"

        if isinstance(batch_cost, float):
            print(f"    {i:<6} {batch_cost:<12.4f} {mini_cost:<12.4f} {sgd_cost:<12.4f}")

    print("    " + "-" * 60)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 12: Practical Tips
    # =========================================================================
    print_section("12. Practical Tips for Gradient Descent")

    print("""
    +=========================================================================+
    |                      PRACTICAL TIPS                                     |
    +=========================================================================+

    1. ALWAYS NORMALIZE/STANDARDIZE FEATURES
    ----------------------------------------
    - Features on different scales cause slow convergence
    - Standardize: (x - mean) / std
    - This is CRUCIAL for gradient descent!

    Before:                          After:
    Feature 1: [0.001, 0.002, ...]   Feature 1: [-1.2, 0.3, ...]
    Feature 2: [1000, 2000, ...]     Feature 2: [-0.8, 1.1, ...]


    2. START WITH REASONABLE LEARNING RATE
    --------------------------------------
    - Try: 0.001, 0.01, 0.1
    - If cost explodes: decrease learning rate
    - If cost decreases too slowly: increase learning rate

    Common starting points:
    - Linear regression: 0.01 - 0.1
    - Neural networks: 0.001 - 0.01


    3. MONITOR THE TRAINING CURVE
    -----------------------------
    Always plot cost vs iteration!

    Healthy curve:     Exploding:        Stuck:
       |               |      *         |*****
       |\\              |     *          |
       | \\             |    *           |
       |  \\___         |   *            |
       +-------->      +-------->       +-------->

    Good!              Decrease lr      Increase lr


    4. USE MINI-BATCHES (Usually!)
    ------------------------------
    - Default batch size: 32
    - Powers of 2 are efficient: 32, 64, 128, 256
    - Larger = more stable, smaller = faster updates


    5. CONSIDER MOMENTUM
    --------------------
    - Default momentum: 0.9
    - Helps with noisy gradients and narrow valleys
    - Almost always helps!


    6. LEARNING RATE SCHEDULES
    --------------------------
    Decrease learning rate over time:
    - Step decay: Halve lr every N epochs
    - Exponential decay: lr = lr_0 * e^(-kt)
    - 1/t decay: lr = lr_0 / (1 + kt)

    +=========================================================================+
    """)

    interactive_check(
        "Should you normalize features before using gradient descent?",
        "yes",
        "Normalization is crucial for fast convergence in gradient descent"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 13: Gradient Descent vs Normal Equation
    # =========================================================================
    print_section("13. When to Use Gradient Descent vs Normal Equation")

    print("""
    +=========================================================================+
    |              COMPARISON: NORMAL EQUATION vs GRADIENT DESCENT            |
    +=========================================================================+

    +---------------------+------------------------+-------------------------+
    | Aspect              | Normal Equation        | Gradient Descent        |
    +---------------------+------------------------+-------------------------+
    | Learning rate       | Not needed             | Must be chosen          |
    | Iterations          | None                   | Many iterations         |
    | Time complexity     | O(n^3) for inverse     | O(kn^2) for k iters     |
    | Feature scaling     | Not needed             | REQUIRED                |
    | Works for           | Only linear regression | Any differentiable cost |
    | Large n (features)  | Slow (matrix inverse)  | Works well              |
    | Large m (samples)   | Works well             | Works well              |
    +---------------------+------------------------+-------------------------+

    Rule of Thumb:

    +-----------------------------------------------------------------------+
    |  n < 10,000 features  ->  Normal equation is fine                     |
    |  n > 10,000 features  ->  Use gradient descent                        |
    |                                                                        |
    |  Non-linear models (neural nets, logistic regression) ->              |
    |                           Gradient descent is the ONLY option         |
    +-----------------------------------------------------------------------+

    Why Gradient Descent for Deep Learning?
    - Neural networks have millions of parameters
    - Cost function is non-convex (many local minima)
    - No closed-form solution exists
    - Gradient descent + backpropagation is the standard approach
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. GRADIENT DESCENT ALGORITHM:
       * theta = theta - alpha * gradient
       * Iteratively move in direction of steepest descent
       * Works for any differentiable cost function

    2. LEARNING RATE:
       * Too small: Slow convergence
       * Too large: Divergence
       * Start with 0.01, adjust as needed

    3. VARIANTS:
       * Batch GD: All samples per update (stable, slow)
       * SGD: 1 sample per update (fast, noisy)
       * Mini-Batch: Best of both worlds (typically 32-128 samples)

    4. MOMENTUM:
       * v = beta * v + gradient
       * theta = theta - alpha * v
       * Accelerates convergence, dampens oscillations
       * Default beta = 0.9

    5. CONVERGENCE:
       * Monitor cost vs iteration
       * Stop when cost change < threshold
       * Use max iterations as safety limit

    6. PRACTICAL TIPS:
       * ALWAYS normalize features
       * Monitor training curve
       * Start with mini-batch GD + momentum
       * Tune learning rate based on cost behavior

    Key Formulas:
    * Cost function: J = (1/2m) * sum((X @ theta - y)^2)
    * Gradient: dJ/d_theta = (1/m) * X^T @ (X @ theta - y)
    * Update: theta = theta - alpha * gradient

    Next Steps:
    -> Complete exercises/03_gradient_descent_exercises.py
    -> Try implementing gradient descent for logistic regression
    -> Explore advanced optimizers: Adam, RMSprop, AdaGrad
    """)

    print("\n" + "=" * 70)
    print("  Congratulations! You've completed ML Basics Lesson 3!")
    print("=" * 70)

if __name__ == "__main__":
    main()
