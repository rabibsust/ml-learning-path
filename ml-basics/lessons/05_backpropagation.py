#!/usr/bin/env python3
"""
=============================================================================
ML BASICS - LESSON 5: Backpropagation
=============================================================================
Interactive lesson covering the backpropagation algorithm for training
neural networks.

Run this file: python 05_backpropagation.py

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
    print(f"\n[?] QUICK CHECK: {question}")
    user_answer = input("Your answer: ").strip()
    if user_answer.lower() == str(correct_answer).lower():
        print("[OK] Correct! Great job!")
        return True
    else:
        print(f"[X] Not quite. The answer is: {correct_answer}")
        if hint:
            print(f"    Hint: {hint}")
        return False

def main():
    print_section("LESSON 5: Backpropagation")

    print("""
    Welcome to Backpropagation!

    Backpropagation is the algorithm that makes neural networks learn.
    It efficiently computes gradients to update weights.

    Topics covered:
    * Loss functions (MSE, Cross-entropy)
    * Chain rule review
    * Backpropagation algorithm step by step
    * Computing gradients for each layer
    * Weight updates
    * Training loop
    * Mini-batch training
    * Hands-on: Implement backpropagation from scratch

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: The Learning Problem
    # =========================================================================
    print_section("1. The Learning Problem")

    print("""
    How does a neural network LEARN?

    The Process:
    1. FORWARD PASS: Compute predictions y_hat from inputs X
    2. COMPUTE LOSS: Measure how wrong the predictions are
    3. BACKWARD PASS: Compute gradients of loss w.r.t. weights
    4. UPDATE WEIGHTS: Adjust weights to reduce loss
    5. REPEAT until convergence

    Diagram:

         Forward Pass
    X ---------> y_hat ---------> Loss
         W, b          compare    L(y_hat, y)
                       with y
                          |
                          |  Compute
                          |  gradients
                          v
                    dL/dW, dL/db
                          |
                          |  Update
                          v
                    W = W - lr * dL/dW
                    b = b - lr * dL/db

    The key question: How do we compute dL/dW for EVERY weight?

    Answer: BACKPROPAGATION using the CHAIN RULE!
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: Loss Functions
    # =========================================================================
    print_section("2. Loss Functions")

    print("""
    The LOSS FUNCTION measures how wrong our predictions are.

    We want to MINIMIZE the loss!

    +------------------+--------------------+------------------------+
    |   Loss Type      |   Formula          |   Use Case            |
    +------------------+--------------------+------------------------+
    | MSE              | mean((y-y_hat)^2)  | Regression            |
    | Cross-Entropy    | -mean(y*log(y_hat))| Classification        |
    | Binary CE        | -y*log(y_hat)      | Binary classification |
    |                  | -(1-y)*log(1-y_hat)|                       |
    +------------------+--------------------+------------------------+
    """)

    input("\nPress Enter to learn about MSE...")

    print("""
    2.1 MEAN SQUARED ERROR (MSE)
    ----------------------------

    Formula: L = (1/n) * Sum((y_i - y_hat_i)^2)

    Or for one sample: L = (y - y_hat)^2

    Properties:
    * Always >= 0
    * L = 0 means perfect prediction
    * Penalizes large errors more (squared)

    Derivative (for one sample):
        dL/dy_hat = -2(y - y_hat) = 2(y_hat - y)

    Used for: Regression problems (predicting continuous values)
    """)

    # MSE demonstration
    def mse_loss(y_true, y_pred):
        return np.mean((y_true - y_pred) ** 2)

    def mse_derivative(y_true, y_pred):
        return 2 * (y_pred - y_true) / len(y_true)

    y_true = np.array([1.0, 2.0, 3.0, 4.0])
    y_pred = np.array([1.2, 1.8, 3.3, 3.9])

    loss = mse_loss(y_true, y_pred)
    grad = mse_derivative(y_true, y_pred)

    print("\n    Example:")
    print(f"    y_true = {y_true}")
    print(f"    y_pred = {y_pred}")
    print(f"    errors = {y_true - y_pred}")
    print(f"    squared errors = {(y_true - y_pred)**2}")
    print(f"    MSE Loss = {loss:.4f}")
    print(f"    dL/dy_pred = {grad}")

    input("\nPress Enter to learn about Cross-Entropy...")

    print("""
    2.2 BINARY CROSS-ENTROPY (BCE)
    ------------------------------

    Formula: L = -(1/n) * Sum(y*log(y_hat) + (1-y)*log(1-y_hat))

    For one sample:
        L = -y*log(y_hat) - (1-y)*log(1-y_hat)

    Why log?
    * When y=1: L = -log(y_hat)
      - If y_hat=0.99: L = 0.01 (small - good!)
      - If y_hat=0.01: L = 4.6 (large - bad!)
    * Heavily penalizes confident wrong predictions

    Loss curve for y=1:

     Loss
      |\\
    5 | \\
      |  \\
    2 |   \\__
      |      ---___
    0 +-----------------> y_hat
      0    0.5    1

    Derivative:
        dL/dy_hat = (y_hat - y) / (y_hat * (1 - y_hat))

    Note: When combined with sigmoid output, simplifies to (y_hat - y)!
    """)

    # BCE demonstration
    def bce_loss(y_true, y_pred):
        epsilon = 1e-15
        y_pred = np.clip(y_pred, epsilon, 1 - epsilon)
        return -np.mean(y_true * np.log(y_pred) + (1 - y_true) * np.log(1 - y_pred))

    y_true = np.array([1, 0, 1, 1, 0])
    y_pred = np.array([0.9, 0.1, 0.8, 0.7, 0.2])

    loss = bce_loss(y_true, y_pred)

    print("\n    Example (Binary Classification):")
    print(f"    y_true = {y_true}")
    print(f"    y_pred = {y_pred}")
    print(f"    BCE Loss = {loss:.4f}")

    # Show individual losses
    print("\n    Breaking it down for each sample:")
    for i in range(len(y_true)):
        if y_true[i] == 1:
            individual_loss = -np.log(y_pred[i])
            print(f"    y={y_true[i]}, y_hat={y_pred[i]:.1f}: -log({y_pred[i]:.1f}) = {individual_loss:.4f}")
        else:
            individual_loss = -np.log(1 - y_pred[i])
            print(f"    y={y_true[i]}, y_hat={y_pred[i]:.1f}: -log(1-{y_pred[i]:.1f}) = {individual_loss:.4f}")

    interactive_check(
        "Which loss is used for binary classification?",
        "cross-entropy",
        "BCE is for binary classification, MSE is for regression"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Chain Rule Review
    # =========================================================================
    print_section("3. Chain Rule Review")

    print("""
    The CHAIN RULE is the foundation of backpropagation.

    If y = f(g(x)), then:

        dy/dx = dy/dg * dg/dx

    Or equivalently:
        dy/dx = f'(g(x)) * g'(x)

    Example 1: Simple chain
    -----------------------
    y = (3x + 2)^2

    Let g = 3x + 2, then y = g^2

    dy/dx = dy/dg * dg/dx
          = 2g * 3
          = 2(3x + 2) * 3
          = 6(3x + 2)
    """)

    # Verify with numerical derivative
    def y_func(x):
        return (3*x + 2)**2

    x = 1.0
    h = 0.0001
    numerical_grad = (y_func(x + h) - y_func(x - h)) / (2 * h)
    analytical_grad = 6 * (3*x + 2)

    print(f"    At x = {x}:")
    print(f"    Numerical gradient: {numerical_grad:.4f}")
    print(f"    Analytical gradient: {analytical_grad:.4f}")

    input("\nPress Enter to see a longer chain...")

    print("""
    Example 2: Longer chain
    -----------------------
    y = sin(x^2 + 3x)

    Let's break it down:
        u = x^2 + 3x
        y = sin(u)

    dy/dx = dy/du * du/dx
          = cos(u) * (2x + 3)
          = cos(x^2 + 3x) * (2x + 3)

    NEURAL NETWORK CONNECTION:

    In a neural network:
        z = W*x + b      (linear)
        a = sigmoid(z)   (activation)
        L = loss(a, y)   (loss)

    By chain rule:
        dL/dW = dL/da * da/dz * dz/dW
    """)

    print("""
    Chain Rule Diagram for Neural Network:

        x ---> z = Wx+b ---> a = sigmoid(z) ---> L = loss(a, y)

        dL/dW = dL/da * da/dz * dz/dW
                  |        |       |
                  v        v       v
               loss    sigmoid   linear
               deriv    deriv    deriv

    We compute derivatives BACKWARD through the chain!
    """)

    interactive_check(
        "If f(x) = (2x)^3, what is df/dx at x=1?",
        "24",
        "df/dx = 3(2x)^2 * 2 = 6(2x)^2 = 6*4 = 24 at x=1"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Backpropagation Algorithm
    # =========================================================================
    print_section("4. Backpropagation Algorithm")

    print("""
    BACKPROPAGATION efficiently computes gradients using the chain rule.

    Key insight: Reuse intermediate computations!

    Consider a 2-layer network:

        x ---> z1 = W1*x+b1 ---> a1 = relu(z1) ---> z2 = W2*a1+b2 ---> a2 = sigmoid(z2) ---> L

    Forward pass (store intermediate values):
        1. z1 = W1 @ x + b1
        2. a1 = relu(z1)
        3. z2 = W2 @ a1 + b2
        4. a2 = sigmoid(z2)
        5. L = loss(a2, y)

    Backward pass (compute gradients right-to-left):
        1. dL/da2 = derivative of loss
        2. da2/dz2 = sigmoid'(z2) = a2*(1-a2)
        3. dL/dz2 = dL/da2 * da2/dz2
        4. dL/dW2 = dL/dz2 * dz2/dW2 = dL/dz2 * a1
        5. dL/db2 = dL/dz2
        6. dL/da1 = dL/dz2 * dz2/da1 = dL/dz2 * W2
        7. Continue backward to layer 1...
    """)

    input("\nPress Enter to see the gradient flow diagram...")

    print("""
    GRADIENT FLOW DIAGRAM:

                    Forward Pass --->

    Input     Linear      ReLU       Linear     Sigmoid    Loss
      x -----> z1 ------> a1 -------> z2 ------> a2 ------> L
               |          |           |          |          |
               |  W1,b1   |           |  W2,b2   |          |
               |          |           |          |          |
               v          v           v          v          v
             dz1        da1         dz2        da2        dL=1
               ^          ^           ^          ^          |
               |          |           |          |          |
               +----------+-----------+----------+----------+
                          <--- Backward Pass

    The gradient dL/dz (called "delta") propagates backward:

        delta2 = dL/dz2 = dL/da2 * sigmoid'(z2)
        delta1 = dL/dz1 = (W2.T @ delta2) * relu'(z1)

    Then weight gradients:
        dW2 = delta2 @ a1.T
        dW1 = delta1 @ x.T
    """)

    input("\nPress Enter to see step-by-step example...")

    # =========================================================================
    # SECTION 5: Step-by-Step Backpropagation Example
    # =========================================================================
    print_section("5. Step-by-Step Backpropagation Example")

    print("""
    Let's trace through backpropagation for a tiny network.

    Network: 1 input -> 1 hidden (ReLU) -> 1 output (Sigmoid)

    Architecture:
        x --[W1,b1]--> z1 --[ReLU]--> a1 --[W2,b2]--> z2 --[Sigmoid]--> y_hat

    Initial values:
        x = 0.5
        y = 1 (target)
        W1 = 0.8, b1 = 0.1
        W2 = 0.6, b2 = 0.2
    """)

    # Initialize
    x = 0.5
    y = 1.0
    W1, b1 = 0.8, 0.1
    W2, b2 = 0.6, 0.2

    def sigmoid(z):
        return 1 / (1 + np.exp(-z))

    def sigmoid_deriv(a):
        return a * (1 - a)

    def relu(z):
        return max(0, z)

    def relu_deriv(z):
        return 1 if z > 0 else 0

    print("\n" + "-" * 60)
    print("FORWARD PASS")
    print("-" * 60)

    # Forward pass
    z1 = W1 * x + b1
    print(f"\n    Step 1: z1 = W1*x + b1 = {W1}*{x} + {b1} = {z1}")

    a1 = relu(z1)
    print(f"    Step 2: a1 = relu(z1) = relu({z1}) = {a1}")

    z2 = W2 * a1 + b2
    print(f"    Step 3: z2 = W2*a1 + b2 = {W2}*{a1} + {b2} = {z2}")

    a2 = sigmoid(z2)
    print(f"    Step 4: a2 = sigmoid(z2) = sigmoid({z2:.4f}) = {a2:.4f}")

    # Loss (BCE for single sample, simplified)
    loss = -(y * np.log(a2) + (1-y) * np.log(1-a2))
    print(f"    Step 5: Loss = -y*log(a2) = -{y}*log({a2:.4f}) = {loss:.4f}")

    print("\n" + "-" * 60)
    print("BACKWARD PASS")
    print("-" * 60)

    # Backward pass
    # For sigmoid + BCE, derivative simplifies to (a2 - y)
    dL_da2 = -y/a2 + (1-y)/(1-a2)
    print(f"\n    Step 1: dL/da2 = {dL_da2:.4f}")
    print(f"            (derivative of BCE w.r.t. prediction)")

    da2_dz2 = sigmoid_deriv(a2)
    print(f"\n    Step 2: da2/dz2 = sigmoid'(z2) = a2*(1-a2) = {da2_dz2:.4f}")

    dL_dz2 = dL_da2 * da2_dz2
    print(f"\n    Step 3: dL/dz2 = dL/da2 * da2/dz2 = {dL_dz2:.4f}")
    print(f"            (Note: For sigmoid+BCE, this equals a2-y = {a2:.4f}-{y} = {a2-y:.4f})")

    dL_dW2 = dL_dz2 * a1
    dL_db2 = dL_dz2
    print(f"\n    Step 4: dL/dW2 = dL/dz2 * a1 = {dL_dz2:.4f} * {a1} = {dL_dW2:.4f}")
    print(f"            dL/db2 = dL/dz2 = {dL_db2:.4f}")

    dL_da1 = dL_dz2 * W2
    print(f"\n    Step 5: dL/da1 = dL/dz2 * W2 = {dL_dz2:.4f} * {W2} = {dL_da1:.4f}")
    print(f"            (gradient flowing back through W2)")

    da1_dz1 = relu_deriv(z1)
    dL_dz1 = dL_da1 * da1_dz1
    print(f"\n    Step 6: da1/dz1 = relu'(z1) = {da1_dz1}")
    print(f"            dL/dz1 = dL/da1 * da1/dz1 = {dL_dz1:.4f}")

    dL_dW1 = dL_dz1 * x
    dL_db1 = dL_dz1
    print(f"\n    Step 7: dL/dW1 = dL/dz1 * x = {dL_dz1:.4f} * {x} = {dL_dW1:.4f}")
    print(f"            dL/db1 = dL/dz1 = {dL_db1:.4f}")

    print("\n" + "-" * 60)
    print("WEIGHT UPDATES (learning rate = 0.1)")
    print("-" * 60)

    lr = 0.1
    W1_new = W1 - lr * dL_dW1
    b1_new = b1 - lr * dL_db1
    W2_new = W2 - lr * dL_dW2
    b2_new = b2 - lr * dL_db2

    print(f"\n    W1: {W1} -> {W1_new:.4f}")
    print(f"    b1: {b1} -> {b1_new:.4f}")
    print(f"    W2: {W2} -> {W2_new:.4f}")
    print(f"    b2: {b2} -> {b2_new:.4f}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Computing Gradients for Each Layer Type
    # =========================================================================
    print_section("6. Computing Gradients for Each Layer Type")

    print("""
    Let's derive gradients for common layer types.

    6.1 LINEAR LAYER
    ----------------
    Forward: z = W @ a_prev + b

    Gradients (given dL/dz):
        dL/dW = dL/dz @ a_prev.T     (outer product)
        dL/db = sum(dL/dz, axis=0)   (sum over batch)
        dL/da_prev = W.T @ dL/dz     (gradient to pass backward)

    Matrix dimensions (batch_size = m):
        a_prev: (m, n_prev)
        W: (n_current, n_prev)
        z: (m, n_current)
        dL/dz: (m, n_current)
        dL/dW: (n_current, n_prev)
        dL/db: (n_current,)
    """)

    input("\nPress Enter to see activation gradients...")

    print("""
    6.2 SIGMOID ACTIVATION
    ----------------------
    Forward: a = 1 / (1 + exp(-z))

    Derivative: da/dz = a * (1 - a)

    Gradient: dL/dz = dL/da * a * (1 - a)

    Note: da/dz is largest when a = 0.5, smallest at 0 or 1
    (This causes vanishing gradient problem!)


    6.3 ReLU ACTIVATION
    -------------------
    Forward: a = max(0, z)

    Derivative: da/dz = 1 if z > 0 else 0

    Gradient: dL/dz = dL/da * (z > 0)

    Simple! Either pass gradient through (z > 0) or block it (z <= 0)


    6.4 TANH ACTIVATION
    -------------------
    Forward: a = tanh(z)

    Derivative: da/dz = 1 - a^2

    Gradient: dL/dz = dL/da * (1 - a^2)
    """)

    print("""
    VISUAL: Activation Derivatives

    Sigmoid derivative:          ReLU derivative:

       0.25 |     *                    1 |          ****
            |    * *                     |          *
            |   *   *                    |          *
            |  *     *                   |          *
          0 |**       **               0 |**********
            +-------------> z            +-------------> z
              -4   0   4                   -4   0   4

    Sigmoid: Gradient is small for extreme values (vanishing!)
    ReLU: Gradient is 1 or 0 (no vanishing for z > 0)
    """)

    interactive_check(
        "What is sigmoid'(z) when sigmoid(z) = 0.5?",
        "0.25",
        "sigmoid'(z) = a*(1-a) = 0.5*(1-0.5) = 0.25"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Weight Updates and Learning Rate
    # =========================================================================
    print_section("7. Weight Updates and Learning Rate")

    print("""
    Once we have gradients, we update weights using GRADIENT DESCENT:

        W_new = W - learning_rate * dL/dW
        b_new = b - learning_rate * dL/db

    The LEARNING RATE (lr) controls step size:

    Learning rate too SMALL:         Learning rate too LARGE:

    Loss                             Loss
      |\\                               |\\
      | \\                              | \\  /\\
      |  \\                             |  \\/  \\
      |   \\_____                       |       \\ /\\
      |         ---___                 |        X  \\_
      +-----------------> epoch        +-----------------> epoch
      Slow convergence                 Oscillation or divergence

    Learning rate just RIGHT:

    Loss
      |\\
      | \\
      |  \\___
      |      ---___
      |            ---
      +-----------------> epoch
      Fast and stable convergence
    """)

    print("""
    LEARNING RATE GUIDELINES:
    +----------------+-----------------------------------------+
    | Typical values | 0.001 to 0.1                           |
    | Start with     | 0.01 or 0.001                          |
    | If loss grows  | Decrease lr                            |
    | If loss stuck  | Increase lr or check other issues      |
    +----------------+-----------------------------------------+

    ADAPTIVE LEARNING RATES (advanced):
    * SGD with momentum
    * RMSprop
    * Adam (most popular)

    These automatically adjust learning rate during training!
    """)

    input("\nPress Enter to see learning rate demo...")

    # Demo: effect of learning rate
    print("\n    Demonstration: Effect of Learning Rate")
    print("    Finding minimum of f(x) = (x-3)^2")

    def f(x):
        return (x - 3) ** 2

    def df(x):
        return 2 * (x - 3)

    print("\n    Starting point: x = 10")
    print("    Optimal: x = 3")
    print("\n    " + "-" * 50)

    for lr in [0.01, 0.1, 0.5, 0.9]:
        x = 10.0
        trajectory = [x]
        for _ in range(10):
            x = x - lr * df(x)
            trajectory.append(x)
        print(f"    lr={lr}: {' -> '.join([f'{t:.2f}' for t in trajectory[:5]])}...")
        print(f"            Final x = {trajectory[-1]:.4f}, f(x) = {f(trajectory[-1]):.4f}")

    print("    " + "-" * 50)
    print("\n    Notice: lr=0.5 works well, lr=0.9 oscillates!")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Training Loop
    # =========================================================================
    print_section("8. The Training Loop")

    print("""
    The TRAINING LOOP is the heart of neural network learning.

    Standard Training Loop:

    ```python
    for epoch in range(num_epochs):
        # 1. Forward pass
        y_pred = model.forward(X)

        # 2. Compute loss
        loss = compute_loss(y_true, y_pred)

        # 3. Backward pass (compute gradients)
        gradients = model.backward(y_true)

        # 4. Update weights
        model.update_weights(learning_rate)

        # 5. (Optional) Log progress
        print(f"Epoch {epoch}: Loss = {loss:.4f}")
    ```

    Key Components:
    1. EPOCH: One complete pass through the training data
    2. FORWARD PASS: Compute predictions
    3. LOSS: Measure prediction error
    4. BACKWARD PASS: Compute gradients via backpropagation
    5. UPDATE: Adjust weights to reduce loss
    """)

    input("\nPress Enter to see training visualization...")

    print("""
    Training Progress Visualization:

    Loss vs Epoch:

    Loss
     4 |*
       | *
     3 |  *
       |   *
     2 |    **
       |      ***
     1 |         ****
       |             *****
     0 +-----------------------> Epoch
       0   10   20   30   40

    Typical patterns:
    * Rapid decrease at first
    * Slower improvement later
    * Eventually plateaus

    Signs of problems:
    * Loss increases: lr too high or bug
    * Loss stuck: lr too low or bad architecture
    * Loss oscillates: lr too high
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Mini-Batch Training
    # =========================================================================
    print_section("9. Mini-Batch Training")

    print("""
    MINI-BATCH training processes data in small batches instead of:
    * All at once (batch gradient descent)
    * One at a time (stochastic gradient descent)

    Comparison:
    +--------------------+------------------+------------------+
    |                    | Batch Size       | Characteristics  |
    +--------------------+------------------+------------------+
    | Batch GD           | All samples      | Stable but slow  |
    | Stochastic GD      | 1 sample         | Noisy but fast   |
    | Mini-batch GD      | 16-256 typically | Best of both!    |
    +--------------------+------------------+------------------+

    Why mini-batch?
    1. GPU efficiency: Parallel matrix operations
    2. Regularization: Noise helps escape local minima
    3. Memory: Can't fit all data in memory
    4. Speed: Update more frequently than batch GD
    """)

    print("""
    Mini-batch Training Loop:

    ```python
    for epoch in range(num_epochs):
        # Shuffle data
        indices = np.random.permutation(n_samples)

        # Process mini-batches
        for i in range(0, n_samples, batch_size):
            # Get batch
            batch_indices = indices[i:i+batch_size]
            X_batch = X[batch_indices]
            y_batch = y[batch_indices]

            # Forward pass
            y_pred = model.forward(X_batch)

            # Backward pass
            model.backward(y_batch)

            # Update weights
            model.update_weights(learning_rate)
    ```

    Batch Size Guidelines:
    +----------------+-----------------------------------------+
    | 32             | Good starting point                     |
    | 64-128         | Often works well                        |
    | 256-512        | Larger batches, more stable gradients   |
    | Powers of 2    | Efficient for GPU                       |
    +----------------+-----------------------------------------+
    """)

    print("""
    Visualization: Gradient Descent Paths

    Batch GD (smooth):          Mini-batch (zigzag):

         \\                           \\  /
          \\                           \\/
           \\                          /\\
            \\                        /  \\
             *                       *

    Mini-batch is noisier but can escape local minima!
    """)

    interactive_check(
        "What's a typical mini-batch size to start with?",
        "32",
        "32 is a common starting point, powers of 2 are efficient for GPUs"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Hands-on - Implement Backpropagation
    # =========================================================================
    print_section("10. Hands-on: Implement Backpropagation from Scratch")

    print("""
    Let's implement a complete neural network with backpropagation!

    We'll build a network to learn the XOR function.

    XOR Truth Table:
    +-------+-------+--------+
    |  x1   |  x2   | output |
    +-------+-------+--------+
    |   0   |   0   |    0   |
    |   0   |   1   |    1   |
    |   1   |   0   |    1   |
    |   1   |   1   |    0   |
    +-------+-------+--------+
    """)

    input("\nPress Enter to see the implementation...")

    print("""
    Complete Neural Network Implementation:
    """)

    class NeuralNetwork:
        """Neural network with backpropagation"""

        def __init__(self, layer_sizes, learning_rate=0.5):
            """
            Initialize the network.

            Args:
                layer_sizes: List of layer sizes [input, hidden1, ..., output]
                learning_rate: Learning rate for weight updates
            """
            self.n_layers = len(layer_sizes) - 1
            self.lr = learning_rate

            # Initialize weights and biases
            np.random.seed(42)
            self.W = []
            self.b = []

            for i in range(self.n_layers):
                n_in = layer_sizes[i]
                n_out = layer_sizes[i + 1]
                # Xavier initialization
                W = np.random.randn(n_out, n_in) * np.sqrt(2.0 / n_in)
                b = np.zeros((1, n_out))
                self.W.append(W)
                self.b.append(b)

        def sigmoid(self, Z):
            """Sigmoid activation"""
            return 1 / (1 + np.exp(-np.clip(Z, -500, 500)))

        def sigmoid_derivative(self, A):
            """Derivative of sigmoid"""
            return A * (1 - A)

        def relu(self, Z):
            """ReLU activation"""
            return np.maximum(0, Z)

        def relu_derivative(self, Z):
            """Derivative of ReLU"""
            return (Z > 0).astype(float)

        def forward(self, X):
            """
            Forward propagation.

            Args:
                X: Input data (batch_size, n_features)

            Returns:
                Output predictions
            """
            self.A = [X]  # Store activations
            self.Z = []   # Store pre-activations

            A = X
            for i in range(self.n_layers):
                # Linear transformation
                Z = A @ self.W[i].T + self.b[i]
                self.Z.append(Z)

                # Activation
                if i < self.n_layers - 1:
                    A = self.relu(Z)  # Hidden layers: ReLU
                else:
                    A = self.sigmoid(Z)  # Output layer: Sigmoid

                self.A.append(A)

            return A

        def compute_loss(self, y_true, y_pred):
            """Binary cross-entropy loss"""
            epsilon = 1e-15
            y_pred = np.clip(y_pred, epsilon, 1 - epsilon)
            loss = -np.mean(
                y_true * np.log(y_pred) +
                (1 - y_true) * np.log(1 - y_pred)
            )
            return loss

        def backward(self, y_true):
            """
            Backward propagation.

            Args:
                y_true: True labels
            """
            m = y_true.shape[0]  # Batch size

            # Initialize gradient storage
            self.dW = [None] * self.n_layers
            self.db = [None] * self.n_layers

            # Output layer gradient (sigmoid + BCE simplifies)
            dA = self.A[-1] - y_true  # (y_pred - y_true)
            dZ = dA  # For sigmoid + BCE

            # Backpropagate through layers
            for i in range(self.n_layers - 1, -1, -1):
                # Compute weight gradients
                self.dW[i] = (1/m) * (dZ.T @ self.A[i])
                self.db[i] = (1/m) * np.sum(dZ, axis=0, keepdims=True)

                # Compute gradient for previous layer (if not first layer)
                if i > 0:
                    dA = dZ @ self.W[i]  # Gradient w.r.t. activation
                    dZ = dA * self.relu_derivative(self.Z[i-1])  # Apply ReLU derivative

        def update_weights(self):
            """Update weights using gradients"""
            for i in range(self.n_layers):
                self.W[i] -= self.lr * self.dW[i]
                self.b[i] -= self.lr * self.db[i]

        def train_step(self, X, y):
            """One complete training step"""
            # Forward pass
            y_pred = self.forward(X)

            # Compute loss
            loss = self.compute_loss(y, y_pred)

            # Backward pass
            self.backward(y)

            # Update weights
            self.update_weights()

            return loss

        def predict(self, X):
            """Make predictions"""
            return (self.forward(X) > 0.5).astype(float)

        def accuracy(self, X, y):
            """Compute accuracy"""
            predictions = self.predict(X)
            return np.mean(predictions == y)

    print("    Class implementation complete!")
    print("\n    Now let's train it on XOR...")

    input("\nPress Enter to train the network...")

    # XOR dataset
    X = np.array([[0, 0],
                  [0, 1],
                  [1, 0],
                  [1, 1]])
    y = np.array([[0],
                  [1],
                  [1],
                  [0]])

    # Create and train network
    print("\n    Network Architecture: [2 -> 4 -> 1]")
    print("    Learning Rate: 0.5")
    print("\n    Training...")
    print("    " + "-" * 50)

    nn = NeuralNetwork([2, 4, 1], learning_rate=0.5)

    # Training loop
    epochs = 10000
    losses = []

    for epoch in range(epochs):
        loss = nn.train_step(X, y)
        losses.append(loss)

        if epoch % 2000 == 0:
            acc = nn.accuracy(X, y)
            print(f"    Epoch {epoch:5d}: Loss = {loss:.6f}, Accuracy = {acc:.0%}")

    # Final results
    print("    " + "-" * 50)
    print(f"\n    Final Loss: {losses[-1]:.6f}")
    print(f"    Final Accuracy: {nn.accuracy(X, y):.0%}")

    # Show predictions
    print("\n    Predictions:")
    print("    " + "-" * 40)
    print(f"    {'Input':^12} | {'Predicted':^10} | {'Actual':^10}")
    print("    " + "-" * 40)

    predictions = nn.forward(X)
    for i in range(4):
        pred = predictions[i, 0]
        actual = y[i, 0]
        pred_class = 1 if pred > 0.5 else 0
        print(f"    [{X[i,0]}, {X[i,1]}]       |   {pred:.4f}   |     {actual}")
    print("    " + "-" * 40)

    input("\nPress Enter to see the loss curve...")

    # ASCII loss curve
    print("\n    Loss Curve (sampled):")
    print()
    max_loss = max(losses[:100])
    rows = 10
    cols = 50
    sample_rate = len(losses) // cols

    for row in range(rows):
        threshold = max_loss * (rows - row) / rows
        line = "    "
        if row == 0:
            line += f"{max_loss:.2f}|"
        elif row == rows - 1:
            line += "0.00|"
        else:
            line += "    |"

        for col in range(cols):
            idx = col * sample_rate
            if idx < len(losses):
                if losses[idx] >= threshold:
                    line += "*"
                else:
                    line += " "
        print(line)

    print("    " + "    +" + "-" * cols)
    print("         0" + " " * (cols//2 - 3) + "Epoch" + " " * (cols//2 - 5) + f"{epochs}")

    input("\nPress Enter to continue to summary...")

    # =========================================================================
    # SECTION 11: Common Issues and Tips
    # =========================================================================
    print_section("11. Common Issues and Tips")

    print("""
    COMMON PROBLEMS AND SOLUTIONS:

    1. LOSS NOT DECREASING
       +-------------------+----------------------------------+
       | Possible Cause    | Solution                         |
       +-------------------+----------------------------------+
       | LR too small      | Increase learning rate           |
       | LR too large      | Decrease learning rate           |
       | Bad initialization| Use Xavier/He initialization     |
       | Bug in code       | Check gradients numerically      |
       +-------------------+----------------------------------+

    2. LOSS EXPLODING (NaN or Inf)
       * Decrease learning rate
       * Add gradient clipping
       * Check for divide-by-zero
       * Use batch normalization

    3. VANISHING GRADIENTS
       * Use ReLU instead of sigmoid/tanh
       * Use skip connections (ResNet)
       * Better initialization
       * Batch normalization

    4. OVERFITTING (train loss low, test loss high)
       * Add regularization (L2, dropout)
       * Get more data
       * Reduce model size
       * Early stopping
    """)

    print("""
    GRADIENT CHECKING:

    Verify your gradients numerically:

    ```python
    def check_gradient(f, x, epsilon=1e-7):
        numerical_grad = (f(x + epsilon) - f(x - epsilon)) / (2 * epsilon)
        return numerical_grad
    ```

    Compare numerical gradient to your analytical gradient.
    They should match to ~5-7 decimal places!
    """)

    input("\nPress Enter to continue to summary...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. LOSS FUNCTIONS
       * MSE: (y - y_hat)^2 for regression
       * Binary Cross-Entropy: -y*log(y_hat) for classification

    2. CHAIN RULE
       * dy/dx = dy/du * du/dx
       * Foundation of backpropagation

    3. BACKPROPAGATION ALGORITHM
       Forward:  x -> z1 -> a1 -> z2 -> a2 -> Loss
       Backward: dW <- dz1 <- da1 <- dz2 <- da2 <- dL

    4. GRADIENT COMPUTATION
       * dL/dW = dL/dz * a_prev.T
       * dL/db = sum(dL/dz)
       * dL/da_prev = W.T * dL/dz

    5. WEIGHT UPDATES
       * W = W - lr * dL/dW
       * Learning rate: typically 0.001 - 0.1

    6. TRAINING LOOP
       * Forward pass -> Loss -> Backward pass -> Update

    7. MINI-BATCH TRAINING
       * Process data in batches (typically 32-256)
       * Balances stability and speed

    Essential Formulas:
    +-------------------------+---------------------------+
    | MSE Loss                | (1/n) * sum((y-y_hat)^2) |
    | BCE Loss                | -mean(y*log(y_hat) + ...) |
    | Sigmoid derivative      | a * (1 - a)              |
    | ReLU derivative         | 1 if z > 0 else 0        |
    | Weight update           | W = W - lr * dW          |
    +-------------------------+---------------------------+

    Next Steps:
    -> Complete exercises/05_backpropagation_exercises.py
    -> Move on to Lesson 6: Optimization and Regularization
    -> Try implementing a network for MNIST digit classification!
    """)

    print("\n" + "=" * 70)
    print("  Congratulations! You've completed Lesson 5: Backpropagation!")
    print("=" * 70)

if __name__ == "__main__":
    main()
