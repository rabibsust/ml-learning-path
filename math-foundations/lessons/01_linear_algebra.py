#!/usr/bin/env python3
"""
=============================================================================
MATH FOUNDATIONS - LESSON 1: Linear Algebra for Machine Learning
=============================================================================
Interactive lesson covering vectors, matrices, and transformations.

Run this file: python 01_linear_algebra.py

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
    print_section("MATH LESSON 1: Linear Algebra")

    print("""
    Welcome to Linear Algebra for Machine Learning!

    Linear algebra is the foundation of machine learning. Almost every
    ML algorithm uses vectors and matrices.

    In this lesson, you'll learn:
    • Scalars, vectors, and matrices
    • Vector operations (addition, dot product, norms)
    • Matrix operations (multiplication, transpose, inverse)
    • Linear transformations
    • Eigenvalues and eigenvectors
    • Why this matters for ML

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: Scalars, Vectors, and Matrices
    # =========================================================================
    print_section("1. Scalars, Vectors, and Matrices")

    print("""
    ┌─────────────┬────────────────────────────────────────────┐
    │ Type        │ Description                                │
    ├─────────────┼────────────────────────────────────────────┤
    │ Scalar      │ A single number: 5, 3.14, -2               │
    │ Vector      │ 1D array of numbers: [1, 2, 3]             │
    │ Matrix      │ 2D array of numbers: [[1,2], [3,4]]        │
    │ Tensor      │ n-dimensional array (generalization)       │
    └─────────────┴────────────────────────────────────────────┘

    In Machine Learning:
    • Scalar: Single measurement (e.g., temperature)
    • Vector: One data sample with features (e.g., [height, weight, age])
    • Matrix: Dataset of samples (rows) × features (columns)
    • Tensor: Multi-dimensional data (e.g., images, video)
    """)

    # Creating with NumPy
    scalar = 5
    vector = np.array([1, 2, 3])
    matrix = np.array([[1, 2, 3],
                       [4, 5, 6],
                       [7, 8, 9]])

    print("    Creating with NumPy:")
    print(f"    scalar = 5")
    print(f"    vector = np.array([1, 2, 3])        → shape: {vector.shape}")
    print(f"    matrix = np.array([[1,2,3],         → shape: {matrix.shape}")
    print(f"                       [4,5,6],")
    print(f"                       [7,8,9]])")

    print(f"\n    vector:\n    {vector}")
    print(f"\n    matrix:\n{matrix}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: Vectors
    # =========================================================================
    print_section("2. Vectors")

    print("""
    A vector is an ordered list of numbers.

    Notation:
    • Row vector: [1, 2, 3]
    • Column vector: [[1],
                      [2],
                      [3]]

    Vector as:
    • A point in space (coordinates)
    • A direction and magnitude
    • A feature representation
    """)

    # Row and column vectors
    row_vec = np.array([1, 2, 3])
    col_vec = np.array([[1], [2], [3]])

    print(f"    Row vector: {row_vec}  shape: {row_vec.shape}")
    print(f"    Column vector:\n{col_vec}  shape: {col_vec.shape}")

    print("""

    ML Context - Feature Vectors:

    A data point with features [height, weight, age] = [170, 65, 25]
    can be represented as a vector.

    A dataset of 100 samples with 3 features is a 100×3 matrix.
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Vector Operations
    # =========================================================================
    print_section("3. Vector Operations")

    print("""
    3.1 Vector Addition
    -------------------
    Add element-wise (vectors must have same shape).
    """)

    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])
    c = a + b

    print(f"    a = {a}")
    print(f"    b = {b}")
    print(f"    a + b = {c}")

    print("""

    3.2 Scalar Multiplication
    -------------------------
    Multiply each element by a scalar.
    """)

    k = 2
    scaled = k * a
    print(f"    k = {k}")
    print(f"    k * a = {scaled}")

    print("""

    3.3 Dot Product (Inner Product)
    -------------------------------
    Sum of element-wise products.

    Formula: a · b = a₁b₁ + a₂b₂ + ... + aₙbₙ

    Result is a SCALAR.
    """)

    dot = np.dot(a, b)
    dot_alt = a @ b  # Modern Python syntax
    dot_manual = sum(a[i] * b[i] for i in range(len(a)))

    print(f"    a = {a}")
    print(f"    b = {b}")
    print(f"    np.dot(a, b) = {dot}")
    print(f"    a @ b = {dot_alt}")
    print(f"    Manual: 1×4 + 2×5 + 3×6 = {dot_manual}")

    print("""

    Why dot product matters in ML:
    • Measures similarity between vectors
    • Used in neural network computations
    • Basis for cosine similarity
    """)

    interactive_check("What is [1,2] · [3,4]? (1×3 + 2×4)", "11",
                     "1×3 = 3, 2×4 = 8, 3+8 = 11")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Vector Norms
    # =========================================================================
    print_section("4. Vector Norms (Length/Magnitude)")

    print("""
    Norms measure the "size" or "length" of a vector.

    L2 Norm (Euclidean):
    ‖v‖₂ = √(v₁² + v₂² + ... + vₙ²)

    L1 Norm (Manhattan):
    ‖v‖₁ = |v₁| + |v₂| + ... + |vₙ|
    """)

    v = np.array([3, 4])

    l2_norm = np.linalg.norm(v)          # Default is L2
    l1_norm = np.linalg.norm(v, ord=1)
    l2_manual = np.sqrt(3**2 + 4**2)

    print(f"    v = {v}")
    print(f"    L2 norm: ‖v‖₂ = √(3² + 4²) = √(9 + 16) = √25 = {l2_norm}")
    print(f"    L1 norm: ‖v‖₁ = |3| + |4| = {l1_norm}")

    print("""

    Normalization - Unit Vectors:
    Dividing by the norm creates a unit vector (length = 1).
    """)

    v = np.array([3, 4])
    unit_v = v / np.linalg.norm(v)
    print(f"    v = {v}")
    print(f"    unit vector = v / ‖v‖ = {unit_v}")
    print(f"    length of unit vector = {np.linalg.norm(unit_v)}")

    print("""

    ML Applications:
    • L2 regularization (Ridge)
    • L1 regularization (Lasso)
    • Feature normalization
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: Matrices
    # =========================================================================
    print_section("5. Matrices")

    print("""
    A matrix is a 2D array of numbers.

    Notation: Matrix A with m rows and n columns is m×n.

        A = [[a₁₁, a₁₂, a₁₃],     ← row 1
             [a₂₁, a₂₂, a₂₃]]     ← row 2
              ↑    ↑    ↑
            col1 col2 col3

    Access: A[i,j] = element at row i, column j
    """)

    A = np.array([[1, 2, 3],
                  [4, 5, 6]])

    print(f"    A =\n{A}")
    print(f"    Shape: {A.shape} (2 rows, 3 columns)")
    print(f"    A[0, 0] = {A[0, 0]}  (first element)")
    print(f"    A[1, 2] = {A[1, 2]}  (row 1, col 2)")
    print(f"    A[0, :] = {A[0, :]}  (first row)")
    print(f"    A[:, 1] = {A[:, 1]}  (second column)")

    print("""

    Special Matrices:
    """)

    I = np.eye(3)
    zeros = np.zeros((2, 3))
    ones = np.ones((2, 2))

    print(f"    Identity matrix (I):\n{I}")
    print(f"\n    Zeros matrix:\n{zeros}")
    print(f"\n    Ones matrix:\n{ones}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Matrix Operations
    # =========================================================================
    print_section("6. Matrix Operations")

    print("""
    6.1 Matrix Addition
    -------------------
    Add element-wise (same shape required).
    """)

    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])
    C = A + B

    print(f"    A =\n{A}")
    print(f"    B =\n{B}")
    print(f"    A + B =\n{C}")

    print("""

    6.2 Transpose
    -------------
    Swap rows and columns: Aᵀ[j,i] = A[i,j]
    """)

    A = np.array([[1, 2, 3],
                  [4, 5, 6]])
    AT = A.T

    print(f"    A (2×3) =\n{A}")
    print(f"    Aᵀ (3×2) =\n{AT}")

    print("""

    6.3 Matrix Multiplication
    -------------------------
    (m×n) @ (n×p) = (m×p)

    IMPORTANT: Number of columns in A must equal rows in B!
    """)

    A = np.array([[1, 2],
                  [3, 4]])
    B = np.array([[5, 6],
                  [7, 8]])
    C = A @ B

    print(f"    A (2×2) =\n{A}")
    print(f"    B (2×2) =\n{B}")
    print(f"    A @ B =\n{C}")
    print("""
    How it works:
    C[0,0] = A[0,:] · B[:,0] = [1,2] · [5,7] = 1×5 + 2×7 = 19
    C[0,1] = A[0,:] · B[:,1] = [1,2] · [6,8] = 1×6 + 2×8 = 22
    """)

    print("""

    NOTE: Matrix multiplication is NOT commutative!
    A @ B ≠ B @ A (in general)
    """)

    BA = B @ A
    print(f"    A @ B =\n{C}")
    print(f"    B @ A =\n{BA}")

    interactive_check(
        "If A is 3×4 and B is 4×2, what shape is A @ B?",
        "3x2",
        "(3×4) @ (4×2) = (3×2)")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Matrix Inverse
    # =========================================================================
    print_section("7. Matrix Inverse")

    print("""
    The inverse of matrix A (written A⁻¹) satisfies:
        A @ A⁻¹ = A⁻¹ @ A = I (identity matrix)

    Only SQUARE matrices can have inverses.
    Not all square matrices have inverses (singular matrices don't).
    """)

    A = np.array([[4, 7],
                  [2, 6]])
    A_inv = np.linalg.inv(A)
    I = A @ A_inv

    print(f"    A =\n{A}")
    print(f"\n    A⁻¹ =\n{A_inv}")
    print(f"\n    A @ A⁻¹ =\n{np.round(I, 10)}")

    print("""

    ML Application:
    Solving linear equations: Ax = b
    Solution: x = A⁻¹b

    Example: Linear regression closed-form solution
    θ = (XᵀX)⁻¹Xᵀy
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Linear Transformations
    # =========================================================================
    print_section("8. Linear Transformations")

    print("""
    Matrix multiplication transforms vectors.

    When you multiply a vector by a matrix:
    y = Ax

    The matrix A transforms vector x into vector y.

    Examples:
    • Scaling
    • Rotation
    • Reflection
    • Shearing
    """)

    # Scaling transformation
    print("\n    Scaling Example:")
    scale_matrix = np.array([[2, 0],
                             [0, 3]])
    v = np.array([1, 1])
    scaled_v = scale_matrix @ v

    print(f"    Scale matrix =\n{scale_matrix}")
    print(f"    Original vector: {v}")
    print(f"    Scaled vector: {scaled_v}")
    print("    (x scaled by 2, y scaled by 3)")

    # Rotation transformation
    print("\n    Rotation Example (90° counterclockwise):")
    theta = np.pi / 2  # 90 degrees
    rotation_matrix = np.array([[np.cos(theta), -np.sin(theta)],
                                [np.sin(theta), np.cos(theta)]])
    v = np.array([1, 0])
    rotated_v = rotation_matrix @ v

    print(f"    Rotation matrix (90°) =\n{np.round(rotation_matrix, 3)}")
    print(f"    Original vector: {v}")
    print(f"    Rotated vector: {np.round(rotated_v, 3)}")

    print("""

    ML Application:
    • Neural network layers: output = W @ input + b
    • PCA: Transform data to principal components
    • Word embeddings: Transform words to vectors
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Eigenvalues and Eigenvectors
    # =========================================================================
    print_section("9. Eigenvalues and Eigenvectors")

    print("""
    For matrix A, an eigenvector v and eigenvalue λ satisfy:
        A @ v = λ * v

    The matrix transforms the eigenvector by just SCALING it!
    The eigenvalue is the scaling factor.

    Interpretation:
    • Eigenvectors: Directions that don't change under transformation
    • Eigenvalues: How much those directions are stretched/shrunk
    """)

    A = np.array([[4, 2],
                  [1, 3]])

    eigenvalues, eigenvectors = np.linalg.eig(A)

    print(f"    A =\n{A}")
    print(f"\n    Eigenvalues: {eigenvalues}")
    print(f"    Eigenvector 1: {eigenvectors[:, 0]}")
    print(f"    Eigenvector 2: {eigenvectors[:, 1]}")

    # Verify: A @ v = λ * v
    v1 = eigenvectors[:, 0]
    lambda1 = eigenvalues[0]
    Av1 = A @ v1
    lambda_v1 = lambda1 * v1

    print(f"\n    Verification: A @ v₁ = λ₁ * v₁")
    print(f"    A @ v₁ = {Av1}")
    print(f"    λ₁ * v₁ = {lambda_v1}")

    print("""

    ML Applications:
    • PCA: Eigenvectors of covariance matrix are principal components
    • PageRank: Eigenvector of link matrix
    • Spectral clustering
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Why This Matters for ML
    # =========================================================================
    print_section("10. Linear Algebra in Machine Learning")

    print("""
    ┌────────────────────────────────────────────────────────────┐
    │              WHERE YOU'LL USE THIS                         │
    ├────────────────────────────────────────────────────────────┤
    │                                                            │
    │  1. DATA REPRESENTATION                                    │
    │     • Dataset: Matrix where rows=samples, cols=features    │
    │     • Images: Flattened into vectors                       │
    │                                                            │
    │  2. NEURAL NETWORKS                                        │
    │     • Forward pass: Y = W @ X + b                          │
    │     • Backpropagation: Gradient matrices                   │
    │                                                            │
    │  3. LINEAR REGRESSION                                      │
    │     • Closed form: θ = (XᵀX)⁻¹Xᵀy                         │
    │     • Predictions: ŷ = X @ θ                               │
    │                                                            │
    │  4. DIMENSIONALITY REDUCTION (PCA)                         │
    │     • Covariance matrix: Cov = XᵀX / n                     │
    │     • Principal components: Eigenvectors                   │
    │                                                            │
    │  5. EMBEDDINGS & SIMILARITY                                │
    │     • Cosine similarity: (a · b) / (‖a‖ × ‖b‖)            │
    │     • Distance metrics                                     │
    │                                                            │
    └────────────────────────────────────────────────────────────┘
    """)

    print("""
    Example - Simple Linear Regression:
    """)

    # Generate sample data
    np.random.seed(42)
    X = np.array([[1, x] for x in range(1, 11)])  # Add bias column
    y = np.array([2*x + 3 + np.random.randn()*0.5 for x in range(1, 11)])

    # Closed-form solution: θ = (XᵀX)⁻¹Xᵀy
    theta = np.linalg.inv(X.T @ X) @ X.T @ y

    print(f"    Data: y ≈ 2x + 3 (with noise)")
    print(f"    X shape: {X.shape}")
    print(f"    y shape: {y.shape}")
    print(f"\n    Closed-form solution: θ = (XᵀX)⁻¹Xᵀy")
    print(f"    θ = {theta}")
    print(f"    Learned: y = {theta[1]:.2f}x + {theta[0]:.2f}")
    print(f"    True: y = 2x + 3")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. Scalars, Vectors, Matrices:
       • Building blocks of ML data structures
       • NumPy arrays for computation

    2. Vector Operations:
       • Addition, scalar multiplication
       • Dot product: similarity measure
       • Norms: vector magnitude

    3. Matrix Operations:
       • Addition, transpose, multiplication
       • Shape compatibility: (m×n) @ (n×p) = (m×p)

    4. Matrix Inverse:
       • A @ A⁻¹ = I
       • Used in solving linear systems

    5. Linear Transformations:
       • Matrices transform vectors
       • Neural network layers are linear transforms + nonlinearity

    6. Eigenvalues/Eigenvectors:
       • Directions preserved under transformation
       • Foundation of PCA

    Essential NumPy Functions:
    • np.array(), np.zeros(), np.ones(), np.eye()
    • np.dot(), @ operator
    • np.linalg.norm(), np.linalg.inv()
    • np.linalg.eig()
    • A.T (transpose)

    Next Steps:
    → Complete exercises/01_linear_algebra_exercises.py
    → Move on to Lesson 2: Calculus
    """)

    print("\n" + "=" * 60)
    print("  🎉 Congratulations! You've completed Math Lesson 1!")
    print("=" * 60)

if __name__ == "__main__":
    main()
