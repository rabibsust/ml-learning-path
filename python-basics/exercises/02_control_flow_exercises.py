#!/usr/bin/env python3
"""
=============================================================================
EXERCISES: Control Flow
=============================================================================
Complete these exercises to practice if statements, loops, and comprehensions.

Instructions:
1. Read each exercise description
2. Write your solution in the designated area
3. Run the file to check your answers: python 02_control_flow_exercises.py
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
    print("  Control Flow - Exercises")
    print("=" * 60)

    score = 0
    total = 10

    # =========================================================================
    # EXERCISE 1: If-Else
    # =========================================================================
    print("\n--- Exercise 1: Grade Calculator ---")
    print("Write a function that returns letter grade based on score:")
    print("  90-100: 'A', 80-89: 'B', 70-79: 'C', 60-69: 'D', <60: 'F'")

    def get_grade(score):
        # YOUR CODE HERE
        grade = None
        # END YOUR CODE
        return grade

    if check("get_grade(95)", "A", get_grade(95)):
        score += 1
    if check("get_grade(82)", "B", get_grade(82)):
        score += 1
    if check("get_grade(55)", "F", get_grade(55)):
        score += 1

    # =========================================================================
    # EXERCISE 2: For Loop - Sum
    # =========================================================================
    print("\n--- Exercise 2: Sum of Numbers ---")
    print("Calculate the sum of numbers from 1 to n (inclusive)")

    def sum_to_n(n):
        # YOUR CODE HERE
        total = 0
        # Hint: Use a for loop with range()
        # END YOUR CODE
        return total

    if check("sum_to_n(5)", 15, sum_to_n(5)):
        score += 1
    if check("sum_to_n(10)", 55, sum_to_n(10)):
        score += 1

    # =========================================================================
    # EXERCISE 3: While Loop - Factorial
    # =========================================================================
    print("\n--- Exercise 3: Factorial ---")
    print("Calculate n! (n factorial) using a while loop")
    print("  5! = 5 × 4 × 3 × 2 × 1 = 120")

    def factorial(n):
        # YOUR CODE HERE
        result = 1
        # Hint: Multiply result by n, then decrease n, until n reaches 1
        # END YOUR CODE
        return result

    if check("factorial(5)", 120, factorial(5)):
        score += 1
    if check("factorial(0)", 1, factorial(0)):
        score += 1

    # =========================================================================
    # EXERCISE 4: List Comprehension - Squares
    # =========================================================================
    print("\n--- Exercise 4: List Comprehension ---")
    print("Create a list of squares of even numbers from 0-10")
    print("  Expected: [0, 4, 16, 36, 64, 100]")

    # YOUR CODE HERE
    even_squares = None  # Use a list comprehension
    # Hint: [x**2 for x in ... if ...]
    # END YOUR CODE

    if check("even_squares", [0, 4, 16, 36, 64, 100], even_squares):
        score += 1

    # =========================================================================
    # EXERCISE 5: FizzBuzz
    # =========================================================================
    print("\n--- Exercise 5: FizzBuzz ---")
    print("Return a list where for each number 1-15:")
    print("  - If divisible by 3 and 5: 'FizzBuzz'")
    print("  - If divisible by 3 only: 'Fizz'")
    print("  - If divisible by 5 only: 'Buzz'")
    print("  - Otherwise: the number as a string")

    def fizzbuzz():
        # YOUR CODE HERE
        result = []
        # END YOUR CODE
        return result

    expected_fb = ['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8',
                   'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
    if check("fizzbuzz()", expected_fb, fizzbuzz()):
        score += 1

    # =========================================================================
    # EXERCISE 6: Find Maximum
    # =========================================================================
    print("\n--- Exercise 6: Find Maximum ---")
    print("Find the maximum value in a list without using max()")

    def find_max(numbers):
        # YOUR CODE HERE
        maximum = None
        # Hint: Start with first element, compare with each subsequent element
        # END YOUR CODE
        return maximum

    if check("find_max([3,1,4,1,5,9,2,6])", 9, find_max([3, 1, 4, 1, 5, 9, 2, 6])):
        score += 1

    # =========================================================================
    # RESULTS
    # =========================================================================
    print("\n" + "=" * 60)
    print(f"  Final Score: {score}/{total}")
    print("=" * 60)

    if score == total:
        print("🎉 Perfect! You've mastered control flow!")
    elif score >= total * 0.7:
        print("👍 Good job! Review the exercises you missed.")
    else:
        print("📚 Keep practicing! Review Lesson 2 and try again.")

if __name__ == "__main__":
    main()
