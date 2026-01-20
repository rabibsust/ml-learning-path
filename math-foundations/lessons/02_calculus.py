#!/usr/bin/env python3
"""
=============================================================================
MATH FOUNDATIONS - LESSON 2: Calculus for Machine Learning
=============================================================================
Interactive lesson covering derivatives, chain rule, and gradients.

Run this file: python 02_calculus.py

Note: This lesson uses NumPy for demonstrations.
Install if needed: pip install numpy
=============================================================================
"""

import numpy as np

def print_section(title):
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def interactive_check(question, correct_answer, hint=""):
    """Interactive quiz function"""
    print(f"\n🤔 QUICK CHECK: {question}")
    user_answer = input("Your answer: ").strip()
    if user_answer.lower() == str(correct_answer).lower():
        print("✅ Correct! Great job!")
        return True
    else:
        print(f"❌ Not quite. The answer is: {correct_answer}")
        if hint:
            print(f"   💡 Hint: {hint}")
        return False

def main():
    print_section("MATH LESSON 2: Calculus for ML")

    print("""
    Welcome to Calculus for Machine Learning!

    Calculus is essential for understanding how ML models LEARN.
    Optimization (finding minimum loss) relies on derivatives.

    In this lesson, you'll learn:
    • Derivatives and their meaning
    • Common derivative rules
    • Partial derivatives
    • The Chain Rule (crucial for backpropagation!)
    • Gradients
    • Gradient Descent intuition

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: What is a Derivative?
    # =========================================================================
    print_section("1. What is a Derivative?")

    print("""
    The derivative measures the RATE OF CHANGE of a function.

    Notation:
    • f'(x) or df/dx - derivative of f with respect to x

    Intuition:
    • Slope of the tangent line at a point
    • How much y changes when x changes a tiny bit

    Definition:
    f'(x) = lim    f(x + h) - f(x)
           h→0    ─────────────────
                        h
    """)

    print("""
    Visual:

          y
          │      ╱     f(x)
          │    ╱╱
          │  ╱─╱── slope = f'(x)
          │╱╱
          └──────────── x

    The derivative f'(x) tells us:
    • If f'(x) > 0: function is increasing
    • If f'(x) < 0: function is decreasing
    • If f'(x) = 0: function has a critical point (max/min)
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: Basic Derivative Rules
    # =========================================================================
    print_section("2. Basic Derivative Rules")

    print("""
    ┌────────────────────────────────────────────────────────────┐
    │                    DERIVATIVE RULES                        │
    ├────────────────────────────────────────────────────────────┤
    │                                                            │
    │  Constant:        d/dx [c] = 0                            │
    │                                                            │
    │  Power Rule:      d/dx [xⁿ] = n·xⁿ⁻¹                      │
    │                                                            │
    │  Sum Rule:        d/dx [f + g] = f' + g'                  │
    │                                                            │
    │  Constant Mult:   d/dx [c·f] = c·f'                       │
    │                                                            │
    │  Product Rule:    d/dx [f·g] = f'g + fg'                  │
    │                                                            │
    │  Quotient Rule:   d/dx [f/g] = (f'g - fg') / g²           │
    │                                                            │
    └────────────────────────────────────────────────────────────┘
    """)

    print("""
    Examples - Power Rule:

    d/dx [x²] = 2x
    d/dx [x³] = 3x²
    d/dx [x¹] = 1
    d/dx [x⁰] = 0  (since x⁰ = 1, a constant)

    Example - Sum Rule:
    d/dx [x² + 3x] = 2x + 3

    Example - Product Rule:
    d/dx [x · x²] = 1·x² + x·2x = x² + 2x² = 3x²
    (Or use power rule: d/dx [x³] = 3x²)
    """)

    interactive_check("What is d/dx [x⁴]?", "4x³",
                     "Power rule: bring down exponent, reduce by 1")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Important Functions for ML
    # =========================================================================
    print_section("3. Important Functions and Their Derivatives")

    print("""
    ┌────────────────────────────────────────────────────────────┐
    │             FUNCTIONS YOU'LL USE IN ML                     │
    ├───────────────────────┬────────────────────────────────────┤
    │ Function f(x)         │ Derivative f'(x)                   │
    ├───────────────────────┼────────────────────────────────────┤
    │ eˣ                    │ eˣ                                 │
    │ ln(x)                 │ 1/x                                │
    │ sin(x)                │ cos(x)                             │
    │ cos(x)                │ -sin(x)                            │
    │ σ(x) = 1/(1+e⁻ˣ)     │ σ(x)(1-σ(x))  (sigmoid)            │
    │ tanh(x)               │ 1 - tanh²(x)                       │
    │ ReLU(x) = max(0,x)    │ 0 if x<0, 1 if x>0                │
    └───────────────────────┴────────────────────────────────────┘
    """)

    print("""
    The Sigmoid Function - Used in Logistic Regression:
    """)

    def sigmoid(x):
        return 1 / (1 + np.exp(-x))

    def sigmoid_derivative(x):
        s = sigmoid(x)
        return s * (1 - s)

    x_vals = np.array([-2, -1, 0, 1, 2])

    print("    σ(x) = 1 / (1 + e⁻ˣ)")
    print("    σ'(x) = σ(x) × (1 - σ(x))")
    print()
    print("    x     σ(x)      σ'(x)")
    print("    " + "-" * 30)
    for x in x_vals:
        print(f"    {x:4}   {sigmoid(x):.4f}    {sigmoid_derivative(x):.4f}")

    print("""

    ReLU - Most Common Activation in Neural Networks:
    """)

    def relu(x):
        return np.maximum(0, x)

    def relu_derivative(x):
        return np.where(x > 0, 1, 0)

    print("    ReLU(x) = max(0, x)")
    print("    ReLU'(x) = 0 if x < 0, else 1")
    print()
    print("    x     ReLU(x)   ReLU'(x)")
    print("    " + "-" * 30)
    for x in x_vals:
        print(f"    {x:4}   {relu(x):6}    {relu_derivative(x):6}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Partial Derivatives
    # =========================================================================
    print_section("4. Partial Derivatives")

    print("""
    When a function has MULTIPLE variables, we can take the derivative
    with respect to ONE variable, treating others as constants.

    Notation: ∂f/∂x (partial derivative of f with respect to x)

    Example:
    f(x, y) = x² + 3xy + y²

    ∂f/∂x = 2x + 3y    (treat y as constant)
    ∂f/∂y = 3x + 2y    (treat x as constant)
    """)

    print("""
    Visual - Partial derivatives in 3D:

                z
                │
                │    ╱╲     f(x,y)
                │   ╱  ╲
                │  ╱    ╲
                └───────────── y
               ╱
              ╱
             x

    ∂f/∂x: slope in the x direction (slice at constant y)
    ∂f/∂y: slope in the y direction (slice at constant x)
    """)

    print("""
    ML Example - Linear Regression Loss:

    Loss(w, b) = (1/n) Σ (y - (wx + b))²

    ∂Loss/∂w = ? (used to update weight w)
    ∂Loss/∂b = ? (used to update bias b)

    These partial derivatives tell us how to adjust w and b
    to reduce the loss!
    """)

    interactive_check(
        "For f(x,y) = x²y + y³, what is ∂f/∂x?",
        "2xy",
        "Treat y as a constant, differentiate x²y")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: The Chain Rule
    # =========================================================================
    print_section("5. The Chain Rule (KEY for Neural Networks!)")

    print("""
    The Chain Rule handles COMPOSITIONS of functions.

    If y = f(g(x)), then:
        dy/dx = df/dg × dg/dx

    Or in other notation:
        (f∘g)'(x) = f'(g(x)) × g'(x)

    "Derivative of outside × derivative of inside"
    """)

    print("""
    Example 1:
    y = (3x + 1)²

    Let u = 3x + 1, so y = u²

    dy/dx = dy/du × du/dx
          = 2u × 3
          = 2(3x + 1) × 3
          = 6(3x + 1)

    Example 2:
    y = e^(x²)

    Let u = x², so y = eᵘ

    dy/dx = dy/du × du/dx
          = eᵘ × 2x
          = e^(x²) × 2x
          = 2x × e^(x²)
    """)

    print("""
    ┌────────────────────────────────────────────────────────────┐
    │              WHY THE CHAIN RULE MATTERS                    │
    ├────────────────────────────────────────────────────────────┤
    │                                                            │
    │  Neural Network:                                           │
    │                                                            │
    │  Input → [Layer 1] → [Layer 2] → [Layer 3] → Loss         │
    │    x       W₁,b₁       W₂,b₂       W₃,b₃       L           │
    │                                                            │
    │  To update W₁, we need ∂L/∂W₁                              │
    │                                                            │
    │  Chain Rule:                                               │
    │  ∂L/∂W₁ = ∂L/∂a₃ × ∂a₃/∂a₂ × ∂a₂/∂a₁ × ∂a₁/∂W₁           │
    │                                                            │
    │  This is BACKPROPAGATION!                                  │
    │                                                            │
    └────────────────────────────────────────────────────────────┘
    """)

    interactive_check(
        "For y = sin(2x), what is dy/dx?",
        "2cos(2x)",
        "Chain rule: cos(2x) × 2")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Gradients
    # =========================================================================
    print_section("6. Gradients")

    print("""
    The GRADIENT is a vector of all partial derivatives.

    For f(x, y, z), the gradient is:

    ∇f = [∂f/∂x, ∂f/∂y, ∂f/∂z]

    Key Properties:
    • Gradient points in direction of STEEPEST INCREASE
    • Magnitude = rate of change in that direction
    • NEGATIVE gradient points toward DECREASE (minimum)
    """)

    print("""
    Example:
    f(x, y) = x² + y²

    ∂f/∂x = 2x
    ∂f/∂y = 2y

    ∇f = [2x, 2y]

    At point (1, 2):
    ∇f = [2, 4]

    This points AWAY from the minimum (0, 0).
    To minimize, we go in the OPPOSITE direction: -∇f = [-2, -4]
    """)

    # Demonstrate gradient numerically
    def f(x, y):
        return x**2 + y**2

    def gradient_f(x, y):
        return np.array([2*x, 2*y])

    point = np.array([1.0, 2.0])
    grad = gradient_f(*point)

    print(f"\n    At point {point}:")
    print(f"    f(x, y) = {f(*point)}")
    print(f"    ∇f = {grad}")
    print(f"    -∇f = {-grad} (direction to minimize)")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Gradient Descent
    # =========================================================================
    print_section("7. Gradient Descent")

    print("""
    Gradient Descent is THE optimization algorithm in ML.

    Algorithm:
    1. Start with random parameters θ
    2. Compute gradient ∇Loss(θ)
    3. Update: θ = θ - α × ∇Loss(θ)
    4. Repeat until convergence

    α (alpha) is the LEARNING RATE - how big steps to take
    """)

    print("""
    Visual:

    Loss
      │
      │  ○ start
      │   ╲
      │    ○
      │     ╲
      │      ○
      │       ╲
      │        ○ minimum
      └─────────────── θ

    Each step moves in the direction that reduces loss.
    """)

    # Demonstrate gradient descent
    print("\n    Demo: Minimizing f(x) = x² using gradient descent")
    print()

    def f(x):
        return x**2

    def grad_f(x):
        return 2*x

    x = 5.0  # Starting point
    learning_rate = 0.1
    history = [x]

    print(f"    Starting at x = {x}, f(x) = {f(x)}")
    print(f"    Learning rate α = {learning_rate}")
    print()
    print("    Step    x         f(x)      gradient")
    print("    " + "-" * 45)

    for step in range(10):
        grad = grad_f(x)
        x = x - learning_rate * grad
        history.append(x)
        print(f"    {step+1:4}    {x:8.4f}  {f(x):8.4f}  {grad:8.4f}")

    print(f"\n    After 10 steps: x ≈ {x:.4f}, f(x) ≈ {f(x):.6f}")
    print("    Minimum is at x = 0, f(x) = 0")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Learning Rate Effects
    # =========================================================================
    print_section("8. Learning Rate Effects")

    print("""
    The learning rate α is crucial:

    ┌────────────────────────────────────────────────────────────┐
    │  α too SMALL:      α just RIGHT:      α too LARGE:         │
    │                                                            │
    │    ╲                  ╲                    ╱╲              │
    │     ╲                  ╲                  ╱  ╲             │
    │      ╲                  ╲                ╱    ╲            │
    │       ╲                  ╲              ╱      ╲           │
    │        ╲                  ╲──          ╱        ╲          │
    │         ╲                              ╱          ╲        │
    │          ╲                                         diverge │
    │                                                            │
    │  Very slow          Converges         Overshoots          │
    │  convergence        quickly           or diverges         │
    └────────────────────────────────────────────────────────────┘
    """)

    print("""
    Demo: Effect of different learning rates
    """)

    def run_gradient_descent(start, lr, steps):
        x = start
        for _ in range(steps):
            x = x - lr * (2*x)  # gradient of x²
        return x

    start = 5.0
    rates = [0.01, 0.1, 0.5, 0.9, 1.1]

    print(f"    Starting at x = {start}")
    print(f"    After 10 steps of gradient descent on f(x) = x²:")
    print()
    print("    Learning Rate    Final x      Status")
    print("    " + "-" * 45)

    for lr in rates:
        final = run_gradient_descent(start, lr, 10)
        if abs(final) < 0.1:
            status = "Converged"
        elif abs(final) < start:
            status = "Slow convergence"
        elif abs(final) > 1000:
            status = "Diverged!"
        else:
            status = "Still converging"
        print(f"    {lr:12}    {final:10.4f}    {status}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Backpropagation Intuition
    # =========================================================================
    print_section("9. Backpropagation Intuition")

    print("""
    Backpropagation = Chain Rule applied systematically.

    Simple Neural Network:
    ┌───────────────────────────────────────────────────────────┐
    │                                                           │
    │  x ──→ [×w₁] ──→ z₁ ──→ [σ] ──→ a₁ ──→ [×w₂] ──→ ŷ ──→ L │
    │                                                           │
    │  Forward Pass: compute ŷ and Loss L                       │
    │                                                           │
    │  Backward Pass: compute gradients using chain rule        │
    │                                                           │
    │  ∂L/∂w₂ = ∂L/∂ŷ × ∂ŷ/∂w₂                                  │
    │                                                           │
    │  ∂L/∂w₁ = ∂L/∂ŷ × ∂ŷ/∂a₁ × ∂a₁/∂z₁ × ∂z₁/∂w₁             │
    │           ↑                                               │
    │        Chain Rule!                                        │
    │                                                           │
    └───────────────────────────────────────────────────────────┘
    """)

    print("""
    Simplified Example:

    Let's trace through:
    • Input: x = 2
    • Weight: w = 3
    • z = w × x = 6
    • Activation: a = σ(z) ≈ 0.9975
    • Loss: L = (y - a)², where y = 1
    • L ≈ (1 - 0.9975)² ≈ 0.0000625

    To update w, we need ∂L/∂w:

    ∂L/∂w = ∂L/∂a × ∂a/∂z × ∂z/∂w
    """)

    # Compute the example
    x = 2
    w = 3
    y = 1

    # Forward
    z = w * x
    a = sigmoid(z)
    L = (y - a)**2

    # Backward
    dL_da = 2 * (a - y)  # = -2(y - a)
    da_dz = a * (1 - a)   # sigmoid derivative
    dz_dw = x

    dL_dw = dL_da * da_dz * dz_dw

    print(f"\n    Forward pass:")
    print(f"    z = w × x = {w} × {x} = {z}")
    print(f"    a = σ({z}) = {a:.6f}")
    print(f"    L = (1 - {a:.6f})² = {L:.8f}")

    print(f"\n    Backward pass:")
    print(f"    ∂L/∂a = 2(a - y) = {dL_da:.6f}")
    print(f"    ∂a/∂z = a(1-a) = {da_dz:.6f}")
    print(f"    ∂z/∂w = x = {dz_dw}")
    print(f"    ∂L/∂w = {dL_da:.6f} × {da_dz:.6f} × {dz_dw} = {dL_dw:.8f}")

    print(f"\n    Update: w_new = w - α × ∂L/∂w")
    learning_rate = 0.1
    w_new = w - learning_rate * dL_dw
    print(f"    w_new = {w} - {learning_rate} × {dL_dw:.8f} = {w_new:.6f}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. Derivatives:
       • Measure rate of change
       • Power rule: d/dx[xⁿ] = nxⁿ⁻¹
       • Key for optimization

    2. Partial Derivatives:
       • Derivative with respect to one variable
       • ∂f/∂x treats other variables as constants

    3. Chain Rule:
       • d/dx[f(g(x))] = f'(g(x)) × g'(x)
       • ESSENTIAL for backpropagation

    4. Gradients:
       • Vector of all partial derivatives
       • Points toward steepest increase
       • -∇f points toward minimum

    5. Gradient Descent:
       • θ = θ - α × ∇Loss(θ)
       • Learning rate α controls step size
       • Core optimization algorithm in ML

    6. Backpropagation:
       • Chain rule applied to neural networks
       • Computes gradients layer by layer

    Key Derivatives for ML:
    • Power: d/dx[xⁿ] = nxⁿ⁻¹
    • Exponential: d/dx[eˣ] = eˣ
    • Sigmoid: σ'(x) = σ(x)(1-σ(x))
    • ReLU: 0 if x<0, 1 if x>0

    Next Steps:
    → Complete exercises/02_calculus_exercises.py
    → Move on to Lesson 3: Statistics
    """)

    print("\n" + "=" * 60)
    print("  🎉 Congratulations! You've completed Math Lesson 2!")
    print("=" * 60)

if __name__ == "__main__":
    main()
