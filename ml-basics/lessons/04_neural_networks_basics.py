#!/usr/bin/env python3
"""
=============================================================================
ML BASICS - LESSON 4: Neural Networks Basics
=============================================================================
Interactive lesson covering the fundamentals of neural networks.

Run this file: python 04_neural_networks_basics.py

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
    print_section("LESSON 4: Neural Networks Basics")

    print("""
    Welcome to Neural Networks!

    Neural networks are the foundation of modern deep learning. In this
    lesson, you'll learn how they work from the ground up.

    Topics covered:
    * Biological inspiration
    * Perceptron and artificial neurons
    * Activation functions (sigmoid, tanh, ReLU, softmax)
    * Feedforward network architecture
    * Forward propagation
    * Multi-layer networks
    * Universal approximation theorem
    * Hands-on: Build a neural network from scratch

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: Biological Inspiration
    # =========================================================================
    print_section("1. Biological Inspiration")

    print("""
    Neural networks are inspired by the brain's structure.

    THE BIOLOGICAL NEURON:

              Dendrites (inputs)
                   \\|/
                    |
        +-----------+-----------+
        |       Cell Body       |
        |      (Nucleus)        |
        +-----------+-----------+
                    |
               Axon (output)
                    |
                   \\|/
          Synaptic Terminals
             (connections)

    How a biological neuron works:
    1. DENDRITES receive signals from other neurons
    2. CELL BODY processes the combined signals
    3. If signal exceeds threshold, neuron "fires"
    4. AXON transmits the output to other neurons
    5. SYNAPSES connect neurons with varying strengths

    Key insight: Learning happens by adjusting synapse strengths!
    """)

    input("\nPress Enter to continue...")

    print("""
    THE ARTIFICIAL NEURON (Perceptron):

                    Inputs           Weights
                       |                |
                       v                v
                    +-----+          +-----+
            x1 ---->| w1  |--------->|     |
                    +-----+          |     |
                    +-----+          |     |
            x2 ---->| w2  |--------->| SUM |---> Activation ---> Output
                    +-----+          |     |      Function
                    +-----+          |     |
            x3 ---->| w3  |--------->|     |
                    +-----+          +-----+
                       |                ^
                       v                |
                    +-----+             |
            1  ---->|  b  |-------------+
                    +-----+
                     Bias

    Mathematical formulation:

        z = w1*x1 + w2*x2 + w3*x3 + b = Sum(wi*xi) + b
        output = activation(z)

    Key components:
    * INPUTS (x): Data features
    * WEIGHTS (w): Learned connection strengths
    * BIAS (b): Threshold adjustment
    * ACTIVATION: Nonlinear transformation
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: The Perceptron
    # =========================================================================
    print_section("2. The Perceptron")

    print("""
    The perceptron (1957, Frank Rosenblatt) was the first artificial neuron.

    It uses a step function as activation:

        output = 1  if (w*x + b) > 0
        output = 0  otherwise

    Step Function:

    output
       |
     1 |         .........
       |         .
       |         .
     0 |.........
       +-------------------> z
                 0
    """)

    # Implement a simple perceptron
    print("\n    Let's implement a perceptron:")

    def step_function(z):
        """Step activation function"""
        return 1 if z > 0 else 0

    def perceptron(x, w, b):
        """Simple perceptron"""
        z = np.dot(x, w) + b
        return step_function(z)

    # Example: AND gate
    print("""
    Example: Learning the AND gate

    Truth table:
    +-------+-------+--------+
    |  x1   |  x2   | output |
    +-------+-------+--------+
    |   0   |   0   |    0   |
    |   0   |   1   |    0   |
    |   1   |   0   |    0   |
    |   1   |   1   |    1   |
    +-------+-------+--------+
    """)

    # AND gate with manual weights
    w_and = np.array([1, 1])
    b_and = -1.5

    print(f"    Weights: w = {w_and}, bias = {b_and}")
    print("\n    Testing:")

    test_cases = [[0, 0], [0, 1], [1, 0], [1, 1]]
    for x in test_cases:
        output = perceptron(np.array(x), w_and, b_and)
        z = np.dot(x, w_and) + b_and
        print(f"    Input: {x} -> z = {z:5.1f} -> Output: {output}")

    print("""
    How it works:
    * z = 1*x1 + 1*x2 - 1.5
    * Only when BOTH x1=1 AND x2=1: z = 1+1-1.5 = 0.5 > 0 -> output=1
    * All other cases: z <= 0 -> output=0
    """)

    interactive_check(
        "What weights and bias could implement OR gate? (format: w1,w2,b)",
        "1,1,-0.5",
        "OR outputs 1 if either input is 1. Try w=[1,1], b=-0.5"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Limitation of Single Perceptron
    # =========================================================================
    print_section("3. The XOR Problem")

    print("""
    A single perceptron can only learn LINEARLY SEPARABLE patterns.

    AND gate (linearly separable):      XOR gate (NOT linearly separable):

      x2                                  x2
       |                                   |
     1 | 0     1                         1 | 1     0
       |       *                           | *     o
       |                                   |
     0 | 0     0                         0 | 0     1
       +---------> x1                      +---------> x1
         0     1                             0     1

    For AND: A line can separate 0s from 1s
    For XOR: No single line can separate 0s from 1s!

    XOR truth table:
    +-------+-------+--------+
    |  x1   |  x2   | output |
    +-------+-------+--------+
    |   0   |   0   |    0   |
    |   0   |   1   |    1   |  <- Different from AND!
    |   1   |   0   |    1   |  <- Different from AND!
    |   1   |   1   |    0   |  <- Different from AND!
    +-------+-------+--------+

    This limitation led to the "AI Winter" in the 1970s.

    Solution: MULTI-LAYER networks with nonlinear activations!
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Activation Functions
    # =========================================================================
    print_section("4. Activation Functions")

    print("""
    Activation functions introduce NONLINEARITY into neural networks.
    Without them, a multi-layer network would just be a linear function!

    Why nonlinearity matters:
    * Linear: f(x) = Wx + b
    * Stacking linear layers: W2(W1*x + b1) + b2 = (W2*W1)*x + (W2*b1 + b2)
    * Still just a linear function! No benefit from multiple layers.
    """)

    # Define activation functions
    def sigmoid(z):
        """Sigmoid activation"""
        return 1 / (1 + np.exp(-np.clip(z, -500, 500)))

    def tanh(z):
        """Tanh activation"""
        return np.tanh(z)

    def relu(z):
        """ReLU activation"""
        return np.maximum(0, z)

    def leaky_relu(z, alpha=0.01):
        """Leaky ReLU activation"""
        return np.where(z > 0, z, alpha * z)

    def softmax(z):
        """Softmax activation for multi-class"""
        exp_z = np.exp(z - np.max(z))  # Subtract max for numerical stability
        return exp_z / np.sum(exp_z)

    print("""
    4.1 SIGMOID (Logistic) Function
    --------------------------------

    sigmoid(z) = 1 / (1 + e^(-z))

    Range: (0, 1)

         1 |              .....
           |           ...
       0.5 |         ..
           |       ...
         0 |......
           +-------------------> z
              -4    0    4

    Properties:
    + Outputs between 0 and 1 (probability-like)
    + Smooth gradient
    - Gradients vanish for large |z| (vanishing gradient problem)
    - Not zero-centered
    - Computationally expensive (exp)

    Use case: Output layer for binary classification
    """)

    # Demonstrate sigmoid
    z_values = np.array([-4, -2, 0, 2, 4])
    print("    Example values:")
    print(f"    z      = {z_values}")
    print(f"    sigmoid(z) = {np.round(sigmoid(z_values), 4)}")

    input("\nPress Enter to continue...")

    print("""
    4.2 TANH (Hyperbolic Tangent) Function
    --------------------------------------

    tanh(z) = (e^z - e^(-z)) / (e^z + e^(-z))

    Range: (-1, 1)

         1 |              .....
           |           ...
         0 |.........
           |       ...
        -1 |......
           +-------------------> z
              -4    0    4

    Properties:
    + Zero-centered (outputs average to 0)
    + Stronger gradients than sigmoid
    - Still has vanishing gradient problem

    Use case: Hidden layers (often better than sigmoid)
    """)

    print("    Example values:")
    print(f"    z      = {z_values}")
    print(f"    tanh(z) = {np.round(tanh(z_values), 4)}")

    input("\nPress Enter to continue...")

    print("""
    4.3 ReLU (Rectified Linear Unit)
    ---------------------------------

    relu(z) = max(0, z)

    Range: [0, infinity)

     output
       |         /
       |        /
       |       /
       |      /
     0 |-----+
       +-------------------> z
            0

    Properties:
    + Computationally efficient
    + No vanishing gradient for z > 0
    + Sparse activation (some neurons output 0)
    - "Dying ReLU": Neurons can get stuck at 0
    - Not zero-centered

    Use case: Default for hidden layers in most networks
    """)

    print("    Example values:")
    print(f"    z      = {z_values}")
    print(f"    relu(z)   = {relu(z_values)}")

    input("\nPress Enter to continue...")

    print("""
    4.4 Leaky ReLU
    ---------------

    leaky_relu(z) = z      if z > 0
                    alpha*z  if z <= 0   (alpha typically 0.01)

    Range: (-infinity, infinity)

     output
       |         /
       |        /
       |       /
       |....../
       |     /
       +-------------------> z
            0

    Properties:
    + Fixes "dying ReLU" problem
    + All other ReLU benefits

    Variants: PReLU (learned alpha), ELU (exponential for z < 0)
    """)

    print("    Example values:")
    print(f"    z      = {z_values}")
    print(f"    leaky_relu(z) = {leaky_relu(z_values)}")

    input("\nPress Enter to continue...")

    print("""
    4.5 SOFTMAX Function
    ---------------------

    softmax(z)_i = e^(z_i) / Sum(e^(z_j))

    Converts a vector of scores into probabilities that sum to 1.

    Example:
        Input logits:  [2.0, 1.0, 0.1]
        After softmax: [0.659, 0.242, 0.099]  (sum = 1.0)

    Properties:
    + Outputs form a probability distribution
    + Emphasizes differences (largest values dominate)
    + Differentiable (important for training)

    Use case: Output layer for multi-class classification
    """)

    logits = np.array([2.0, 1.0, 0.1])
    probs = softmax(logits)
    print("    Example:")
    print(f"    Input logits: {logits}")
    print(f"    Softmax output: {np.round(probs, 3)}")
    print(f"    Sum: {np.sum(probs):.4f}")

    interactive_check(
        "Which activation is best for binary classification output?",
        "sigmoid",
        "Sigmoid outputs values between 0 and 1, perfect for probability of class 1"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: Feedforward Network Architecture
    # =========================================================================
    print_section("5. Feedforward Network Architecture")

    print("""
    A feedforward neural network (multilayer perceptron) consists of:
    * Input layer: Receives features
    * Hidden layer(s): Learns representations
    * Output layer: Produces predictions

    Architecture diagram for a 2-layer network (2-3-2):

        Input Layer      Hidden Layer     Output Layer
        (2 neurons)      (3 neurons)      (2 neurons)

            x1 ----+-----> h1 ----+------> y1
                   |\\    /|\\     /|\\
                   | \\  / | \\   / | \\
                   |  \\/  |  \\ /  |  \\
                   |  /\\  |   X   |   \\
                   | /  \\ |  / \\  |    \\
                   |/    \\|/   \\ |/     \\
            x2 ----+-----> h2 ---+-------> y2
                   |\\    /|      |
                   | \\  / |      |
                   |  \\/  |      |
                   |  /\\  |      |
                   | /  \\ |      |
                   |/    \\|      |
                   +-----> h3 ---+

        Each arrow represents a learned weight.
        Total parameters = (2*3 + 3) + (3*2 + 2) = 9 + 8 = 17
                          (W1 and b1) + (W2 and b2)
    """)

    input("\nPress Enter to continue...")

    print("""
    Network notation:

        Layer 0 (input):  n[0] = 2 neurons (input features)
        Layer 1 (hidden): n[1] = 3 neurons
        Layer 2 (output): n[2] = 2 neurons

    Weight matrices:
        W[1]: Shape (n[1], n[0]) = (3, 2)  -- connects input to hidden
        W[2]: Shape (n[2], n[1]) = (2, 3)  -- connects hidden to output

    Bias vectors:
        b[1]: Shape (n[1],) = (3,)
        b[2]: Shape (n[2],) = (2,)

    Matrix dimensions:
    +-----------+-------------+--------+--------+----------+
    | Layer     | Input shape | W shape| b shape| Out shape|
    +-----------+-------------+--------+--------+----------+
    | Hidden    | (2,)        | (3,2)  | (3,)   | (3,)     |
    | Output    | (3,)        | (2,3)  | (2,)   | (2,)     |
    +-----------+-------------+--------+--------+----------+
    """)

    interactive_check(
        "For a network with layers [4, 10, 5, 2], what's the shape of W[2]?",
        "5x10",
        "W[l] has shape (n[l], n[l-1]). Layer 2 has 5 neurons, layer 1 has 10."
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Forward Propagation
    # =========================================================================
    print_section("6. Forward Propagation")

    print("""
    Forward propagation computes the network's output given an input.

    For each layer l:
        1. Linear transformation: z[l] = W[l] @ a[l-1] + b[l]
        2. Activation: a[l] = activation(z[l])

    Where:
        a[0] = x (input)
        a[L] = y_hat (output prediction)

    Diagram:

        x ---> [z[1] = W[1]@x + b[1]] ---> [a[1] = relu(z[1])]
                       |
                       v
               [z[2] = W[2]@a[1] + b[2]] ---> [a[2] = sigmoid(z[2])] ---> y_hat
    """)

    input("\nPress Enter to continue...")

    print("\n    Let's implement forward propagation step by step:")

    # Initialize a small network
    np.random.seed(42)

    # Network: 2 -> 3 -> 1
    W1 = np.random.randn(3, 2) * 0.5
    b1 = np.zeros(3)
    W2 = np.random.randn(1, 3) * 0.5
    b2 = np.zeros(1)

    print(f"""
    Network architecture: 2 -> 3 -> 1

    W1 (3x2):
{W1.round(3)}

    b1 (3,): {b1.round(3)}

    W2 (1x3):
{W2.round(3)}

    b2 (1,): {b2.round(3)}
    """)

    # Forward pass for single input
    x = np.array([0.5, 0.8])
    print(f"    Input: x = {x}")

    # Layer 1
    z1 = W1 @ x + b1
    a1 = relu(z1)
    print(f"\n    Layer 1 (Hidden):")
    print(f"    z1 = W1 @ x + b1 = {z1.round(4)}")
    print(f"    a1 = relu(z1) = {a1.round(4)}")

    # Layer 2
    z2 = W2 @ a1 + b2
    a2 = sigmoid(z2)
    print(f"\n    Layer 2 (Output):")
    print(f"    z2 = W2 @ a1 + b2 = {z2.round(4)}")
    print(f"    a2 = sigmoid(z2) = {a2.round(4)}")

    print(f"\n    Final output: y_hat = {a2.round(4)}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Building a Neural Network Class
    # =========================================================================
    print_section("7. Building a Neural Network from Scratch")

    print("""
    Let's build a complete neural network class with NumPy!

    This network will:
    * Support arbitrary layer sizes
    * Use ReLU for hidden layers, Sigmoid for output
    * Implement forward propagation
    """)

    print("""
    class NeuralNetwork:

        def __init__(self, layer_sizes):
            '''Initialize network with given layer sizes.

            Args:
                layer_sizes: List like [input_size, hidden1, hidden2, ..., output]
            '''
            self.layers = len(layer_sizes) - 1
            self.weights = []
            self.biases = []

            # Initialize weights with Xavier initialization
            for i in range(self.layers):
                n_in, n_out = layer_sizes[i], layer_sizes[i+1]
                W = np.random.randn(n_out, n_in) * np.sqrt(2.0 / n_in)
                b = np.zeros(n_out)
                self.weights.append(W)
                self.biases.append(b)
    """)

    input("\nPress Enter to see the forward pass implementation...")

    print("""
        def forward(self, X):
            '''Forward propagation.

            Args:
                X: Input data of shape (n_features,) or (n_samples, n_features)

            Returns:
                Output predictions
            '''
            self.activations = [X]  # Store for backprop
            self.z_values = []

            A = X
            for i in range(self.layers):
                Z = A @ self.weights[i].T + self.biases[i]
                self.z_values.append(Z)

                # ReLU for hidden, Sigmoid for output
                if i < self.layers - 1:
                    A = np.maximum(0, Z)  # ReLU
                else:
                    A = 1 / (1 + np.exp(-Z))  # Sigmoid

                self.activations.append(A)

            return A
    """)

    input("\nPress Enter to see the full implementation in action...")

    # Full implementation
    class NeuralNetwork:
        """Simple feedforward neural network"""

        def __init__(self, layer_sizes):
            """Initialize network.

            Args:
                layer_sizes: List of layer sizes [input, hidden1, ..., output]
            """
            self.layers = len(layer_sizes) - 1
            self.weights = []
            self.biases = []

            np.random.seed(42)
            for i in range(self.layers):
                n_in, n_out = layer_sizes[i], layer_sizes[i+1]
                # Xavier initialization
                W = np.random.randn(n_out, n_in) * np.sqrt(2.0 / n_in)
                b = np.zeros(n_out)
                self.weights.append(W)
                self.biases.append(b)

        def relu(self, Z):
            return np.maximum(0, Z)

        def sigmoid(self, Z):
            return 1 / (1 + np.exp(-np.clip(Z, -500, 500)))

        def forward(self, X):
            """Forward propagation"""
            self.activations = [X]
            self.z_values = []

            A = X
            for i in range(self.layers):
                Z = A @ self.weights[i].T + self.biases[i]
                self.z_values.append(Z)

                if i < self.layers - 1:
                    A = self.relu(Z)
                else:
                    A = self.sigmoid(Z)

                self.activations.append(A)

            return A

    # Create and test network
    print("    Creating network with architecture [2, 4, 3, 1]:")
    nn = NeuralNetwork([2, 4, 3, 1])

    print("\n    Network structure:")
    for i, (W, b) in enumerate(zip(nn.weights, nn.biases)):
        print(f"    Layer {i+1}: W shape = {W.shape}, b shape = {b.shape}")

    # Test forward pass
    X_test = np.array([[0.5, 0.3],
                       [0.2, 0.8],
                       [0.9, 0.1]])

    print(f"\n    Input X (3 samples, 2 features):\n{X_test}")

    output = nn.forward(X_test)
    print(f"\n    Output predictions:\n{output.round(4)}")

    print("""
    Each row is a prediction for one input sample.
    The sigmoid output is between 0 and 1 (like a probability).
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Multi-layer Networks and XOR
    # =========================================================================
    print_section("8. Multi-layer Networks: Solving XOR")

    print("""
    Remember the XOR problem that a single perceptron couldn't solve?

    A 2-layer network CAN solve it!

    XOR Network Architecture:

        x1 ----+-----> h1 ----+
               |\\    /|       \\
               | \\  / |        \\
               |  \\/  |         +----> output
               |  /\\  |        /
               | /  \\ |       /
               |/    \\|      /
        x2 ----+-----> h2 ---+

    The hidden layer learns intermediate features:
    * h1 learns (x1 OR x2)
    * h2 learns (x1 AND x2)
    * Output learns (h1 AND NOT h2) = XOR!
    """)

    # Manually set weights for XOR
    print("\n    Let's verify with manually set weights:")

    # Hidden layer: [OR, AND]
    W_hidden = np.array([[1, 1],    # OR-like neuron
                         [1, 1]])   # AND-like neuron
    b_hidden = np.array([-0.5, -1.5])

    # Output layer: h1 AND NOT h2
    W_output = np.array([[1, -2]])  # Takes OR, subtracts 2*AND
    b_output = np.array([-0.5])

    def xor_network(x):
        # Hidden layer
        z_hidden = x @ W_hidden.T + b_hidden
        h = (z_hidden > 0).astype(float)  # Step activation

        # Output layer
        z_output = h @ W_output.T + b_output
        y = (z_output > 0).astype(float)  # Step activation

        return y, h, z_hidden, z_output

    print("\n    Testing XOR network:")
    print("    " + "-" * 60)
    print(f"    {'Input':^12} | {'Hidden (h1,h2)':^16} | {'Output':^8} | {'Expected':^8}")
    print("    " + "-" * 60)

    xor_inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    xor_expected = np.array([0, 1, 1, 0])

    for x, expected in zip(xor_inputs, xor_expected):
        y, h, z_h, z_o = xor_network(x)
        print(f"    {str(x):^12} | {str(h):^16} | {str(y[0]):^8} | {str(expected):^8}")

    print("    " + "-" * 60)

    print("""
    How it works:
    * Hidden neuron h1 (OR-like): fires when x1 OR x2 is 1
    * Hidden neuron h2 (AND-like): fires only when x1 AND x2 are 1
    * Output: fires when h1=1 AND h2=0 (XOR = OR AND NOT AND)
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Universal Approximation Theorem
    # =========================================================================
    print_section("9. Universal Approximation Theorem")

    print("""
    UNIVERSAL APPROXIMATION THEOREM:

    A feedforward network with:
    * A single hidden layer
    * Finite number of neurons
    * Non-linear activation function

    Can approximate ANY continuous function to arbitrary precision!

    Visual intuition:

    Target function:                 Approximation with neurons:

        |    *****                       |    ___
        |   *     *                      |   /   \\
        |  *       *                     |  /     \\
        | *         *                    | /       \\
        |*           *                   |/         \\
        +--------------->                +--------------->

    Each neuron can learn a "bump" or "step".
    Many neurons together can approximate complex shapes!

    IMPORTANT CAVEATS:
    * Theorem guarantees EXISTENCE, not how to FIND the weights
    * May need exponentially many neurons for some functions
    * Deep networks are often more efficient than wide ones
    * Theorem doesn't say anything about generalization
    """)

    input("\nPress Enter to continue...")

    print("""
    Why DEEP networks?

    Consider approximating a function that varies in n dimensions.

    Shallow network (1 hidden layer):
    * May need O(k^n) neurons (exponential!)

    Deep network (multiple layers):
    * Often needs only O(k*n) neurons (polynomial!)

    Deep networks learn HIERARCHICAL features:

        Layer 1: Edges, simple patterns
               |
               v
        Layer 2: Shapes, textures
               |
               v
        Layer 3: Object parts
               |
               v
        Layer 4: Objects, concepts

    Each layer builds on the previous one!
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Hands-on - Complete Neural Network
    # =========================================================================
    print_section("10. Hands-on: Complete Neural Network")

    print("""
    Let's put it all together and build a network that learns!

    We'll create a network that learns to classify points inside vs
    outside a circle.

    Dataset:
    * Input: (x, y) coordinates
    * Output: 1 if inside circle (x^2 + y^2 < 0.5), 0 otherwise
    """)

    # Generate circular dataset
    np.random.seed(42)
    n_samples = 200

    # Generate random points
    X = np.random.randn(n_samples, 2)
    # Labels: inside circle of radius sqrt(0.5)
    y = (X[:, 0]**2 + X[:, 1]**2 < 1.5).astype(float).reshape(-1, 1)

    print(f"\n    Generated {n_samples} samples")
    print(f"    X shape: {X.shape}")
    print(f"    y shape: {y.shape}")
    print(f"    Class distribution: {int(y.sum())} inside, {int(n_samples - y.sum())} outside")

    # Visualize with ASCII
    print("""
    Dataset visualization (simplified):

                    Outside (0)      Inside (1)

                     o   o           *   *
                   o   o   o       * * * * *
                  o         o     *   * *   *
                  o         o     *         *
                   o   o   o       * * * * *
                     o   o           *   *

    The network must learn the circular decision boundary!
    """)

    input("\nPress Enter to train the network...")

    # Enhanced neural network with training
    class TrainableNN:
        """Neural network with training capability"""

        def __init__(self, layer_sizes, learning_rate=0.1):
            self.layers = len(layer_sizes) - 1
            self.lr = learning_rate
            self.weights = []
            self.biases = []

            np.random.seed(42)
            for i in range(self.layers):
                n_in, n_out = layer_sizes[i], layer_sizes[i+1]
                W = np.random.randn(n_out, n_in) * np.sqrt(2.0 / n_in)
                b = np.zeros((1, n_out))
                self.weights.append(W)
                self.biases.append(b)

        def sigmoid(self, Z):
            return 1 / (1 + np.exp(-np.clip(Z, -500, 500)))

        def sigmoid_derivative(self, A):
            return A * (1 - A)

        def relu(self, Z):
            return np.maximum(0, Z)

        def relu_derivative(self, Z):
            return (Z > 0).astype(float)

        def forward(self, X):
            """Forward pass storing intermediate values"""
            self.A = [X]  # Activations
            self.Z = []   # Pre-activations

            for i in range(self.layers):
                Z = self.A[-1] @ self.weights[i].T + self.biases[i]
                self.Z.append(Z)

                if i < self.layers - 1:
                    A = self.relu(Z)
                else:
                    A = self.sigmoid(Z)
                self.A.append(A)

            return self.A[-1]

        def compute_loss(self, y_true, y_pred):
            """Binary cross-entropy loss"""
            epsilon = 1e-15
            y_pred = np.clip(y_pred, epsilon, 1 - epsilon)
            return -np.mean(y_true * np.log(y_pred) + (1 - y_true) * np.log(1 - y_pred))

        def backward(self, y_true):
            """Backward pass computing gradients"""
            m = y_true.shape[0]
            self.dW = []
            self.db = []

            # Output layer gradient
            dA = self.A[-1] - y_true  # Derivative of BCE + sigmoid

            for i in range(self.layers - 1, -1, -1):
                if i == self.layers - 1:
                    dZ = dA  # Combined derivative for sigmoid + BCE
                else:
                    dZ = dA * self.relu_derivative(self.Z[i])

                dW = (1/m) * dZ.T @ self.A[i]
                db = (1/m) * np.sum(dZ, axis=0, keepdims=True)

                self.dW.insert(0, dW)
                self.db.insert(0, db)

                if i > 0:
                    dA = dZ @ self.weights[i]

        def update_weights(self):
            """Update weights using gradients"""
            for i in range(self.layers):
                self.weights[i] -= self.lr * self.dW[i]
                self.biases[i] -= self.lr * self.db[i]

        def train_step(self, X, y):
            """One training step"""
            y_pred = self.forward(X)
            loss = self.compute_loss(y, y_pred)
            self.backward(y)
            self.update_weights()
            return loss

        def predict(self, X):
            """Make predictions"""
            return (self.forward(X) > 0.5).astype(float)

        def accuracy(self, X, y):
            """Compute accuracy"""
            return np.mean(self.predict(X) == y)

    # Train the network
    print("\n    Training network [2 -> 8 -> 4 -> 1]...")
    print("    " + "-" * 50)

    nn = TrainableNN([2, 8, 4, 1], learning_rate=0.5)

    epochs = 1000
    print_every = 200

    for epoch in range(epochs):
        loss = nn.train_step(X, y)

        if epoch % print_every == 0 or epoch == epochs - 1:
            acc = nn.accuracy(X, y)
            print(f"    Epoch {epoch:4d}: Loss = {loss:.4f}, Accuracy = {acc:.2%}")

    print("    " + "-" * 50)

    # Final evaluation
    final_acc = nn.accuracy(X, y)
    print(f"\n    Final accuracy: {final_acc:.2%}")

    # Show some predictions
    print("\n    Sample predictions:")
    print("    " + "-" * 45)
    print(f"    {'Point (x, y)':^20} | {'Predicted':^10} | {'Actual':^10}")
    print("    " + "-" * 45)

    for i in range(5):
        pred = nn.predict(X[i:i+1])[0, 0]
        actual = y[i, 0]
        print(f"    ({X[i, 0]:6.3f}, {X[i, 1]:6.3f})    |    {int(pred):^6}    |    {int(actual):^6}")

    print("    " + "-" * 45)

    input("\nPress Enter to continue to summary...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. BIOLOGICAL INSPIRATION
       * Neurons receive inputs, process them, and fire outputs
       * Learning = adjusting connection strengths (weights)

    2. PERCEPTRON
       * Basic building block: output = activation(w*x + b)
       * Can only learn linearly separable patterns

    3. ACTIVATION FUNCTIONS
       +------------+------------------+-------------------------+
       | Function   | Range            | Use Case               |
       +------------+------------------+-------------------------+
       | Sigmoid    | (0, 1)           | Binary output          |
       | Tanh       | (-1, 1)          | Hidden layers          |
       | ReLU       | [0, inf)         | Default hidden layers  |
       | Softmax    | (0, 1), sum=1    | Multi-class output     |
       +------------+------------------+-------------------------+

    4. NETWORK ARCHITECTURE
       * Input layer -> Hidden layers -> Output layer
       * W[l] shape: (n[l], n[l-1])

    5. FORWARD PROPAGATION
       * z[l] = W[l] @ a[l-1] + b[l]
       * a[l] = activation(z[l])

    6. UNIVERSAL APPROXIMATION
       * Neural networks can approximate any continuous function
       * Deep networks are more efficient than shallow ones

    Essential Formulas:
       sigmoid(z) = 1 / (1 + e^(-z))
       relu(z) = max(0, z)
       softmax(z)_i = e^(z_i) / sum(e^(z_j))

    Next Steps:
    -> Complete exercises/04_neural_networks_exercises.py
    -> Move on to Lesson 5: Backpropagation
    """)

    print("\n" + "=" * 70)
    print("  Congratulations! You've completed Lesson 4: Neural Networks Basics!")
    print("=" * 70)

if __name__ == "__main__":
    main()
