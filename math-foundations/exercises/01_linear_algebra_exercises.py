#!/usr/bin/env python3
"""
=============================================================================
EXERCISES: Linear Algebra
=============================================================================
Complete these exercises to practice vectors, matrices, and operations.

Instructions:
1. Read each exercise description
2. Write your solution using NumPy
3. Run the file to check your answers: python 01_linear_algebra_exercises.py
=============================================================================
"""

import numpy as np

def check(name, expected, actual, rtol=1e-5):
    """Helper function to check answers"""
    if np.allclose(expected, actual, rtol=rtol):
        print(f"✅ {name}: Correct!")
        return True
    else:
        print(f"❌ {name}: Expected {expected}, got {actual}")
        return False

def main():
    print("=" * 60)
    print("  Linear Algebra - Exercises")
    print("=" * 60)

    score = 0
    total = 10

    # =========================================================================
    # EXERCISE 1: Create Vectors
    # =========================================================================
    print("\n--- Exercise 1: Create Vectors ---")
    print("Create: v1 = [1, 2, 3, 4, 5] as a NumPy array")
    print("Create: v2 = [5, 4, 3, 2, 1] as a NumPy array")

    # YOUR CODE HERE
    v1 = None
    v2 = None
    # END YOUR CODE

    if check("v1", np.array([1, 2, 3, 4, 5]), v1):
        score += 1
    if check("v2", np.array([5, 4, 3, 2, 1]), v2):
        score += 1

    # =========================================================================
    # EXERCISE 2: Vector Operations
    # =========================================================================
    print("\n--- Exercise 2: Vector Operations ---")
    print("Given v1 and v2 from above, compute:")
    print("  - sum_vec: v1 + v2")
    print("  - dot_prod: dot product of v1 and v2")

    v1 = np.array([1, 2, 3, 4, 5])
    v2 = np.array([5, 4, 3, 2, 1])

    # YOUR CODE HERE
    sum_vec = None
    dot_prod = None
    # END YOUR CODE

    if check("sum_vec", np.array([6, 6, 6, 6, 6]), sum_vec):
        score += 1
    if check("dot_prod", 35, dot_prod):
        score += 1

    # =========================================================================
    # EXERCISE 3: Vector Norm
    # =========================================================================
    print("\n--- Exercise 3: Vector Norm ---")
    print("Compute the L2 norm (Euclidean length) of v = [3, 4]")

    v = np.array([3, 4])

    # YOUR CODE HERE
    l2_norm = None  # Hint: use np.linalg.norm()
    # END YOUR CODE

    if check("L2 norm of [3,4]", 5.0, l2_norm):
        score += 1

    # =========================================================================
    # EXERCISE 4: Create Matrix
    # =========================================================================
    print("\n--- Exercise 4: Create Matrix ---")
    print("Create a 3x3 matrix:")
    print("  [[1, 2, 3],")
    print("   [4, 5, 6],")
    print("   [7, 8, 9]]")

    # YOUR CODE HERE
    A = None
    # END YOUR CODE

    expected_A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    if check("Matrix A", expected_A, A):
        score += 1

    # =========================================================================
    # EXERCISE 5: Matrix Transpose
    # =========================================================================
    print("\n--- Exercise 5: Matrix Transpose ---")
    print("Compute the transpose of matrix A")

    A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

    # YOUR CODE HERE
    A_T = None  # Hint: use .T or np.transpose()
    # END YOUR CODE

    expected_T = np.array([[1, 4, 7], [2, 5, 8], [3, 6, 9]])
    if check("Transpose of A", expected_T, A_T):
        score += 1

    # =========================================================================
    # EXERCISE 6: Matrix Multiplication
    # =========================================================================
    print("\n--- Exercise 6: Matrix Multiplication ---")
    print("Compute A @ B where:")
    print("  A = [[1, 2], [3, 4]]")
    print("  B = [[5, 6], [7, 8]]")

    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])

    # YOUR CODE HERE
    C = None  # Hint: use @ operator or np.dot()
    # END YOUR CODE

    expected_C = np.array([[19, 22], [43, 50]])
    if check("A @ B", expected_C, C):
        score += 1

    # =========================================================================
    # EXERCISE 7: Matrix Inverse
    # =========================================================================
    print("\n--- Exercise 7: Matrix Inverse ---")
    print("Compute the inverse of A = [[4, 7], [2, 6]]")

    A = np.array([[4, 7], [2, 6]])

    # YOUR CODE HERE
    A_inv = None  # Hint: use np.linalg.inv()
    # END YOUR CODE

    expected_inv = np.array([[0.6, -0.7], [-0.2, 0.4]])
    if check("Inverse of A", expected_inv, A_inv):
        score += 1

    # =========================================================================
    # EXERCISE 8: Linear System
    # =========================================================================
    print("\n--- Exercise 8: Solve Linear System ---")
    print("Solve Ax = b where:")
    print("  A = [[2, 1], [1, 3]]")
    print("  b = [4, 5]")
    print("Find x (Hint: x = A^(-1) @ b)")

    A = np.array([[2, 1], [1, 3]])
    b = np.array([4, 5])

    # YOUR CODE HERE
    x = None  # Hint: use np.linalg.solve() or compute inverse
    # END YOUR CODE

    expected_x = np.array([1.4, 1.2])
    if check("Solution x", expected_x, x):
        score += 1

    # =========================================================================
    # RESULTS
    # =========================================================================
    print("\n" + "=" * 60)
    print(f"  Final Score: {score}/{total}")
    print("=" * 60)

    if score == total:
        print("🎉 Perfect! You've mastered linear algebra basics!")
    elif score >= total * 0.7:
        print("👍 Good job! Review the exercises you missed.")
    else:
        print("📚 Keep practicing! Review the linear algebra lesson.")

if __name__ == "__main__":
    main()
