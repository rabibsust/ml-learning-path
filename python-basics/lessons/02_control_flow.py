#!/usr/bin/env python3
"""
=============================================================================
LESSON 2: Control Flow in Python
=============================================================================
Interactive lesson covering if/else, loops, and control statements.

Run this file: python 02_control_flow.py
=============================================================================
"""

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
    print_section("LESSON 2: Control Flow")

    print("""
    Welcome to Lesson 2!

    Control flow determines which code runs and when.

    In this lesson, you'll learn:
    • Conditional statements (if, elif, else)
    • Comparison and logical operators
    • Loops (for, while)
    • Loop control (break, continue, pass)
    • List comprehensions

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: If Statements
    # =========================================================================
    print_section("1. If Statements")

    print("""
    The 'if' statement executes code only when a condition is True.

    Syntax:
        if condition:
            # code to run if condition is True

    Example:
    """)

    age = 18
    print(f"    age = {age}")
    print("""
    if age >= 18:
        print("You are an adult")
    """)

    if age >= 18:
        print("    Output: You are an adult")

    print("""
    ⚠️  IMPORTANT: Python uses INDENTATION (4 spaces) to define code blocks!
        No curly braces {} like other languages.
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: If-Else
    # =========================================================================
    print_section("2. If-Else Statements")

    print("""
    'else' provides code to run when the condition is False.

    Syntax:
        if condition:
            # runs if True
        else:
            # runs if False

    Example:
    """)

    temperature = 35
    print(f"    temperature = {temperature}")
    print("""
    if temperature > 30:
        print("It's hot!")
    else:
        print("It's not hot")
    """)

    if temperature > 30:
        print("    Output: It's hot!")
    else:
        print("    Output: It's not hot")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: If-Elif-Else
    # =========================================================================
    print_section("3. If-Elif-Else Chains")

    print("""
    'elif' (else if) allows multiple conditions.

    Syntax:
        if condition1:
            # runs if condition1 is True
        elif condition2:
            # runs if condition2 is True
        elif condition3:
            # runs if condition3 is True
        else:
            # runs if all conditions are False

    Example - Grade Calculator:
    """)

    score = 85
    print(f"    score = {score}")
    print("""
    if score >= 90:
        grade = 'A'
    elif score >= 80:
        grade = 'B'
    elif score >= 70:
        grade = 'C'
    elif score >= 60:
        grade = 'D'
    else:
        grade = 'F'
    """)

    if score >= 90:
        grade = 'A'
    elif score >= 80:
        grade = 'B'
    elif score >= 70:
        grade = 'C'
    elif score >= 60:
        grade = 'D'
    else:
        grade = 'F'

    print(f"    Output: grade = '{grade}'")

    interactive_check("If score = 75, what grade would be assigned?", "C",
                     "75 >= 70 is True, so grade = 'C'")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Logical Operators
    # =========================================================================
    print_section("4. Logical Operators")

    print("""
    Combine conditions with: and, or, not

    ┌──────────┬────────────────────────────────────────┐
    │ Operator │ Description                            │
    ├──────────┼────────────────────────────────────────┤
    │ and      │ True if BOTH conditions are True       │
    │ or       │ True if AT LEAST ONE condition is True │
    │ not      │ Reverses the boolean value             │
    └──────────┴────────────────────────────────────────┘

    Examples:
    """)

    age = 25
    has_license = True

    print(f"    age = {age}, has_license = {has_license}")
    print()
    print(f"    age >= 18 and has_license = {age >= 18 and has_license}")
    print(f"    age < 18 or has_license = {age < 18 or has_license}")
    print(f"    not has_license = {not has_license}")

    print("""

    Real-world example:

    if age >= 18 and has_license:
        print("You can drive")
    """)

    if age >= 18 and has_license:
        print("    Output: You can drive")

    interactive_check("What is True and False or True?", "True",
                     "'and' is evaluated first: (True and False) = False, then False or True = True")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: For Loops
    # =========================================================================
    print_section("5. For Loops")

    print("""
    'for' loops iterate over sequences (lists, strings, ranges, etc.)

    Syntax:
        for item in sequence:
            # code to run for each item

    Example 1 - Iterating over a list:
    """)

    fruits = ["apple", "banana", "cherry"]
    print(f"    fruits = {fruits}")
    print("""
    for fruit in fruits:
        print(fruit)
    """)
    print("    Output:")
    for fruit in fruits:
        print(f"        {fruit}")

    print("""

    Example 2 - Using range():

    range(5)       → 0, 1, 2, 3, 4
    range(2, 6)    → 2, 3, 4, 5
    range(0, 10, 2) → 0, 2, 4, 6, 8
    """)

    print("    for i in range(5):")
    print("        print(i)")
    print("    Output:", end=" ")
    for i in range(5):
        print(i, end=" ")
    print()

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: While Loops
    # =========================================================================
    print_section("6. While Loops")

    print("""
    'while' loops repeat AS LONG AS a condition is True.

    Syntax:
        while condition:
            # code to repeat

    ⚠️  WARNING: Make sure the condition eventually becomes False,
        or you'll create an infinite loop!

    Example - Countdown:
    """)

    print("""
    count = 5
    while count > 0:
        print(count)
        count -= 1    # Same as: count = count - 1
    print("Blast off!")
    """)

    print("    Output:")
    count = 5
    while count > 0:
        print(f"        {count}")
        count -= 1
    print("        Blast off!")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Break, Continue, Pass
    # =========================================================================
    print_section("7. Loop Control: break, continue, pass")

    print("""
    ┌──────────┬─────────────────────────────────────────┐
    │ Statement│ Description                             │
    ├──────────┼─────────────────────────────────────────┤
    │ break    │ Exit the loop immediately               │
    │ continue │ Skip to the next iteration              │
    │ pass     │ Do nothing (placeholder)                │
    └──────────┴─────────────────────────────────────────┘
    """)

    print("    Example - break:")
    print("""
    for i in range(10):
        if i == 5:
            break
        print(i)
    """)
    print("    Output:", end=" ")
    for i in range(10):
        if i == 5:
            break
        print(i, end=" ")
    print("  (stops at 5)")

    print("\n    Example - continue:")
    print("""
    for i in range(5):
        if i == 2:
            continue
        print(i)
    """)
    print("    Output:", end=" ")
    for i in range(5):
        if i == 2:
            continue
        print(i, end=" ")
    print("  (skips 2)")

    interactive_check("What numbers are printed: for i in range(4): if i == 1: continue; print(i)",
                     "0 2 3", "It prints all numbers 0-3 except 1")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Nested Loops
    # =========================================================================
    print_section("8. Nested Loops")

    print("""
    Loops inside loops are called "nested loops".

    Example - Multiplication table:
    """)

    print("""
    for i in range(1, 4):
        for j in range(1, 4):
            print(f"{i} x {j} = {i*j}")
    """)

    print("    Output:")
    for i in range(1, 4):
        for j in range(1, 4):
            print(f"        {i} x {j} = {i*j}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Enumerate and Zip
    # =========================================================================
    print_section("9. Useful Loop Tools: enumerate() and zip()")

    print("""
    enumerate() - Get index AND value:
    """)

    colors = ["red", "green", "blue"]
    print(f"    colors = {colors}")
    print("""
    for index, color in enumerate(colors):
        print(f"{index}: {color}")
    """)
    print("    Output:")
    for index, color in enumerate(colors):
        print(f"        {index}: {color}")

    print("""

    zip() - Iterate over multiple sequences together:
    """)

    names = ["Alice", "Bob", "Charlie"]
    ages = [25, 30, 35]
    print(f"    names = {names}")
    print(f"    ages = {ages}")
    print("""
    for name, age in zip(names, ages):
        print(f"{name} is {age}")
    """)
    print("    Output:")
    for name, age in zip(names, ages):
        print(f"        {name} is {age}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: List Comprehensions
    # =========================================================================
    print_section("10. List Comprehensions")

    print("""
    A concise way to create lists from loops.

    Syntax:
        [expression for item in iterable if condition]

    Example 1 - Squares:
    """)

    print("    # Traditional way:")
    print("    squares = []")
    print("    for x in range(5):")
    print("        squares.append(x ** 2)")

    squares = [x ** 2 for x in range(5)]
    print(f"\n    # List comprehension:")
    print(f"    squares = [x ** 2 for x in range(5)]")
    print(f"    → {squares}")

    print("""

    Example 2 - With condition (filter):
    """)

    evens = [x for x in range(10) if x % 2 == 0]
    print(f"    evens = [x for x in range(10) if x % 2 == 0]")
    print(f"    → {evens}")

    print("""

    Example 3 - Transform strings:
    """)

    words = ["hello", "world"]
    upper = [word.upper() for word in words]
    print(f"    words = {words}")
    print(f"    upper = [word.upper() for word in words]")
    print(f"    → {upper}")

    interactive_check("What is [x*2 for x in [1,2,3]]?", "[2, 4, 6]",
                     "Each element is multiplied by 2")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 11: Ternary Operator
    # =========================================================================
    print_section("11. Ternary (Conditional) Operator")

    print("""
    A one-line if-else expression.

    Syntax:
        value_if_true if condition else value_if_false

    Example:
    """)

    age = 20
    print(f"    age = {age}")
    status = "adult" if age >= 18 else "minor"
    print(f'    status = "adult" if age >= 18 else "minor"')
    print(f'    → status = "{status}"')

    print("""

    Useful in list comprehensions:
    """)

    numbers = [1, 2, 3, 4, 5]
    labels = ["even" if n % 2 == 0 else "odd" for n in numbers]
    print(f"    numbers = {numbers}")
    print(f'    labels = ["even" if n % 2 == 0 else "odd" for n in numbers]')
    print(f"    → {labels}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 12: Match Statement (Python 3.10+)
    # =========================================================================
    print_section("12. Match Statement (Python 3.10+)")

    print("""
    Pattern matching - similar to switch/case in other languages.

    Syntax:
        match value:
            case pattern1:
                # code
            case pattern2:
                # code
            case _:
                # default (underscore matches anything)

    Example:
    """)

    command = "start"
    print(f'    command = "{command}"')
    print("""
    match command:
        case "start":
            print("Starting...")
        case "stop":
            print("Stopping...")
        case "pause":
            print("Pausing...")
        case _:
            print("Unknown command")
    """)

    match command:
        case "start":
            print("    Output: Starting...")
        case "stop":
            print("    Output: Stopping...")
        case "pause":
            print("    Output: Pausing...")
        case _:
            print("    Output: Unknown command")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. Conditionals:
       • if, elif, else for branching
       • Logical operators: and, or, not
       • Ternary: value_if_true if condition else value_if_false

    2. For Loops:
       • for item in sequence: ...
       • range(start, stop, step)
       • enumerate() for index + value
       • zip() for parallel iteration

    3. While Loops:
       • while condition: ...
       • Watch out for infinite loops!

    4. Loop Control:
       • break - exit loop
       • continue - skip iteration
       • pass - do nothing

    5. List Comprehensions:
       • [expression for item in iterable if condition]
       • Concise and Pythonic!

    Next Steps:
    → Complete exercises/02_control_flow_exercises.py
    → Move on to Lesson 3: Functions
    """)

    print("\n" + "=" * 60)
    print("  🎉 Congratulations! You've completed Lesson 2!")
    print("=" * 60)

if __name__ == "__main__":
    main()
