#!/usr/bin/env python3
"""
=============================================================================
EXERCISES: Object-Oriented Programming
=============================================================================
Complete these exercises to practice classes, inheritance, and OOP concepts.

Instructions:
1. Read each exercise description
2. Write your solution in the designated area
3. Run the file to check your answers: python 01_oop_exercises.py
=============================================================================
"""

def check(name, expected, actual):
    """Helper function to check answers"""
    if expected == actual:
        print(f"✅ {name}: Correct!")
        return True
    else:
        print(f"❌ {name}: Expected {expected}, got {actual}")
        return False

def main():
    print("=" * 60)
    print("  Object-Oriented Programming - Exercises")
    print("=" * 60)

    score = 0
    total = 8

    # =========================================================================
    # EXERCISE 1: Basic Class
    # =========================================================================
    print("\n--- Exercise 1: Create a Rectangle Class ---")
    print("Create a class Rectangle with:")
    print("  - __init__(self, width, height)")
    print("  - area() method returning width * height")
    print("  - perimeter() method returning 2 * (width + height)")

    # YOUR CODE HERE
    class Rectangle:
        pass  # Replace with your implementation
    # END YOUR CODE

    try:
        rect = Rectangle(5, 3)
        if check("Rectangle(5,3).area()", 15, rect.area()):
            score += 1
        if check("Rectangle(5,3).perimeter()", 16, rect.perimeter()):
            score += 1
    except Exception as e:
        print(f"❌ Error: {e}")

    # =========================================================================
    # EXERCISE 2: Class with Property
    # =========================================================================
    print("\n--- Exercise 2: BankAccount Class ---")
    print("Create a BankAccount class with:")
    print("  - __init__(self, owner, balance=0)")
    print("  - deposit(amount) method")
    print("  - withdraw(amount) method (prevent negative balance)")
    print("  - balance property (read-only)")

    # YOUR CODE HERE
    class BankAccount:
        pass  # Replace with your implementation
    # END YOUR CODE

    try:
        account = BankAccount("Alice", 100)
        account.deposit(50)
        if check("After deposit(50)", 150, account.balance):
            score += 1
        account.withdraw(30)
        if check("After withdraw(30)", 120, account.balance):
            score += 1
        account.withdraw(200)  # Should not go negative
        if check("After withdraw(200) [should fail]", 120, account.balance):
            score += 1
    except Exception as e:
        print(f"❌ Error: {e}")

    # =========================================================================
    # EXERCISE 3: Inheritance
    # =========================================================================
    print("\n--- Exercise 3: Shape Inheritance ---")
    print("Create a base class Shape and derived classes:")
    print("  - Shape: has name property")
    print("  - Circle(radius): area = π * r²")
    print("  - Square(side): area = side²")
    print("  Both should have area() method")

    import math

    # YOUR CODE HERE
    class Shape:
        pass

    class Circle(Shape):
        pass

    class Square(Shape):
        pass
    # END YOUR CODE

    try:
        circle = Circle(5)
        square = Square(4)
        expected_circle_area = math.pi * 25
        if abs(circle.area() - expected_circle_area) < 0.001:
            print(f"✅ Circle(5).area(): Correct!")
            score += 1
        else:
            print(f"❌ Circle(5).area(): Expected {expected_circle_area:.2f}")
        if check("Square(4).area()", 16, square.area()):
            score += 1
    except Exception as e:
        print(f"❌ Error: {e}")

    # =========================================================================
    # EXERCISE 4: Magic Methods
    # =========================================================================
    print("\n--- Exercise 4: Vector Class with Magic Methods ---")
    print("Create a Vector class with:")
    print("  - __init__(self, x, y)")
    print("  - __add__ for vector addition")
    print("  - __str__ returning 'Vector(x, y)'")
    print("  - __eq__ for equality comparison")

    # YOUR CODE HERE
    class Vector:
        pass  # Replace with your implementation
    # END YOUR CODE

    try:
        v1 = Vector(1, 2)
        v2 = Vector(3, 4)
        v3 = v1 + v2
        if check("Vector(1,2) + Vector(3,4)", Vector(4, 6), v3):
            score += 1
    except Exception as e:
        print(f"❌ Error: {e}")

    # =========================================================================
    # RESULTS
    # =========================================================================
    print("\n" + "=" * 60)
    print(f"  Final Score: {score}/{total}")
    print("=" * 60)

    if score == total:
        print("🎉 Perfect! You've mastered OOP!")
    elif score >= total * 0.7:
        print("👍 Good job! Review the exercises you missed.")
    else:
        print("📚 Keep practicing! Review the OOP lesson and try again.")

if __name__ == "__main__":
    main()
