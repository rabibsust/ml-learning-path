#!/usr/bin/env python3
"""
=============================================================================
EXERCISES: Variables and Data Types
=============================================================================
Complete these exercises to practice what you learned in Lesson 1.

Instructions:
1. Read each exercise description
2. Write your solution in the designated area
3. Run the file to check your answers: python 01_variables_exercises.py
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
    print("  Variables and Data Types - Exercises")
    print("=" * 60)

    score = 0
    total = 10

    # =========================================================================
    # EXERCISE 1: Create variables
    # =========================================================================
    print("\n--- Exercise 1: Create Variables ---")
    print("Create three variables:")
    print("  - my_name: your name as a string")
    print("  - my_age: your age as an integer")
    print("  - my_height: your height in meters as a float")

    # YOUR CODE HERE
    my_name = "Your Name"  # Change this
    my_age = 25            # Change this
    my_height = 1.75       # Change this
    # END YOUR CODE

    if isinstance(my_name, str) and len(my_name) > 0:
        print(f"✅ my_name is a string: '{my_name}'")
        score += 1
    else:
        print("❌ my_name should be a non-empty string")

    if isinstance(my_age, int):
        print(f"✅ my_age is an integer: {my_age}")
        score += 1
    else:
        print("❌ my_age should be an integer")

    if isinstance(my_height, float):
        print(f"✅ my_height is a float: {my_height}")
        score += 1
    else:
        print("❌ my_height should be a float")

    # =========================================================================
    # EXERCISE 2: Type Conversion
    # =========================================================================
    print("\n--- Exercise 2: Type Conversion ---")
    print("Convert the string '42' to an integer and store in 'num'")

    string_num = "42"

    # YOUR CODE HERE
    num = None  # Convert string_num to an integer
    # END YOUR CODE

    if check("num", 42, num):
        score += 1

    # =========================================================================
    # EXERCISE 3: String Operations
    # =========================================================================
    print("\n--- Exercise 3: String Operations ---")
    print("Given the string 'Hello World', create:")
    print("  - upper_text: the string in uppercase")
    print("  - text_length: the length of the string")
    print("  - first_char: the first character")

    text = "Hello World"

    # YOUR CODE HERE
    upper_text = None    # Make text uppercase
    text_length = None   # Get length of text
    first_char = None    # Get first character
    # END YOUR CODE

    if check("upper_text", "HELLO WORLD", upper_text):
        score += 1
    if check("text_length", 11, text_length):
        score += 1
    if check("first_char", "H", first_char):
        score += 1

    # =========================================================================
    # EXERCISE 4: F-strings
    # =========================================================================
    print("\n--- Exercise 4: F-strings ---")
    print("Create an f-string that says 'My name is [name] and I am [age] years old'")

    name = "Alice"
    age = 30

    # YOUR CODE HERE
    greeting = None  # Create the f-string
    # END YOUR CODE

    expected = "My name is Alice and I am 30 years old"
    if check("greeting", expected, greeting):
        score += 1

    # =========================================================================
    # EXERCISE 5: Boolean Logic
    # =========================================================================
    print("\n--- Exercise 5: Boolean Logic ---")
    print("Given x = 10 and y = 5, determine:")
    print("  - is_greater: True if x > y")
    print("  - is_equal: True if x == y")
    print("  - both_positive: True if both x > 0 AND y > 0")

    x = 10
    y = 5

    # YOUR CODE HERE
    is_greater = None      # Is x greater than y?
    is_equal = None        # Are x and y equal?
    both_positive = None   # Are both positive?
    # END YOUR CODE

    if check("is_greater", True, is_greater):
        score += 1
    if check("is_equal", False, is_equal):
        score += 1
    if check("both_positive", True, both_positive):
        score += 1

    # =========================================================================
    # RESULTS
    # =========================================================================
    print("\n" + "=" * 60)
    print(f"  Final Score: {score}/{total}")
    print("=" * 60)

    if score == total:
        print("🎉 Perfect! You've mastered variables and data types!")
    elif score >= total * 0.7:
        print("👍 Good job! Review the exercises you missed.")
    else:
        print("📚 Keep practicing! Review Lesson 1 and try again.")

if __name__ == "__main__":
    main()
