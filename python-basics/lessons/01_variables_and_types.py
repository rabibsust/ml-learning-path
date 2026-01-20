#!/usr/bin/env python3
"""
=============================================================================
LESSON 1: Variables and Data Types in Python
=============================================================================
Interactive lesson covering Python's fundamental data types and variables.

Run this file: python 01_variables_and_types.py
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
    print_section("LESSON 1: Variables and Data Types")

    print("""
    Welcome to your first Python lesson!

    In this lesson, you'll learn:
    • What variables are and how to create them
    • Python's basic data types (int, float, str, bool)
    • Type conversion and checking
    • Naming conventions

    Let's get started! Press Enter to continue...
    """)
    input()

    # =========================================================================
    # SECTION 1: What is a Variable?
    # =========================================================================
    print_section("1. What is a Variable?")

    print("""
    A variable is like a labeled box that stores a value.

    In Python, you create a variable by:
        variable_name = value

    Examples:
    """)

    # Live demonstration
    name = "Alice"
    age = 25
    height = 5.8
    is_student = True

    print(f"    name = 'Alice'       → name stores: {name}")
    print(f"    age = 25             → age stores: {age}")
    print(f"    height = 5.8         → height stores: {height}")
    print(f"    is_student = True    → is_student stores: {is_student}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: Data Types
    # =========================================================================
    print_section("2. Python's Basic Data Types")

    print("""
    Python has several built-in data types:

    ┌─────────────┬──────────────────┬─────────────────────────┐
    │ Type        │ Description      │ Examples                │
    ├─────────────┼──────────────────┼─────────────────────────┤
    │ int         │ Whole numbers    │ 42, -7, 0, 1000000      │
    │ float       │ Decimal numbers  │ 3.14, -0.5, 2.0         │
    │ str         │ Text strings     │ "hello", 'world'        │
    │ bool        │ True/False       │ True, False             │
    │ NoneType    │ No value         │ None                    │
    └─────────────┴──────────────────┴─────────────────────────┘
    """)

    # Interactive: Check types
    print("\n📝 TRY IT YOURSELF:")
    print("    Use type() to check the type of any value")
    print()

    examples = [42, 3.14, "hello", True, None]
    for ex in examples:
        print(f"    type({repr(ex):10}) → {type(ex).__name__}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Integers (int)
    # =========================================================================
    print_section("3. Integers (int)")

    print("""
    Integers are whole numbers (positive, negative, or zero).
    Python can handle arbitrarily large integers!
    """)

    # Demonstrations
    a = 100
    b = -50
    c = 0
    big_number = 10 ** 100  # 10 to the power of 100

    print(f"    a = 100              → {a}")
    print(f"    b = -50              → {b}")
    print(f"    c = 0                → {c}")
    print(f"    big_number = 10**100 → {big_number}")

    print("\n    Integer Operations:")
    print(f"    a + b = {a + b}           (addition)")
    print(f"    a - b = {a - b}           (subtraction)")
    print(f"    a * b = {a * b}         (multiplication)")
    print(f"    a // b = {a // b}           (integer division)")
    print(f"    a % b = {a % b}             (modulo/remainder)")
    print(f"    a ** 2 = {a ** 2}        (exponentiation)")

    interactive_check("What is 17 % 5? (remainder when 17 is divided by 5)", "2",
                     "17 = 5*3 + 2, so remainder is 2")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Floats
    # =========================================================================
    print_section("4. Floating Point Numbers (float)")

    print("""
    Floats are numbers with decimal points.
    """)

    pi = 3.14159
    temperature = -40.0
    scientific = 6.022e23  # Scientific notation

    print(f"    pi = 3.14159         → {pi}")
    print(f"    temperature = -40.0  → {temperature}")
    print(f"    scientific = 6.022e23 → {scientific}")

    print("\n    ⚠️  IMPORTANT: Float Precision")
    print("    Floats can have small precision errors:")
    print(f"    0.1 + 0.2 = {0.1 + 0.2}")
    print("    (Expected 0.3, but computers use binary!)")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: Strings
    # =========================================================================
    print_section("5. Strings (str)")

    print("""
    Strings are sequences of characters (text).
    Use single quotes ('') or double quotes ("").
    """)

    greeting = "Hello, World!"
    name = 'Python'
    multiline = """This is a
    multiline string"""

    print(f'    greeting = "Hello, World!"')
    print(f"    name = 'Python'")
    print(f'    multiline = """..."""')

    print("\n    String Operations:")
    s = "Python"
    print(f'    s = "{s}"')
    print(f'    len(s) = {len(s)}              (length)')
    print(f'    s.upper() = "{s.upper()}"      (uppercase)')
    print(f'    s.lower() = "{s.lower()}"      (lowercase)')
    print(f'    s[0] = "{s[0]}"                (first character)')
    print(f'    s[-1] = "{s[-1]}"              (last character)')
    print(f'    s[0:3] = "{s[0:3]}"            (slicing)')
    print(f'    "Py" in s = {"Py" in s}          (contains)')

    print("\n    String Concatenation:")
    first = "Hello"
    second = "World"
    print(f'    "{first}" + " " + "{second}" = "{first + " " + second}"')

    print("\n    f-strings (formatted strings):")
    name = "Alice"
    age = 25
    print(f'    f"My name is {{name}}" → "My name is {name}"')
    print(f'    f"I am {{age}} years old" → "I am {age} years old"')

    interactive_check('What is "hello"[1]?', "e",
                     "Indexing starts at 0, so index 1 is the second character")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Booleans
    # =========================================================================
    print_section("6. Booleans (bool)")

    print("""
    Booleans represent True or False values.
    They're essential for conditional logic.
    """)

    is_raining = True
    is_sunny = False

    print(f"    is_raining = True    → {is_raining}")
    print(f"    is_sunny = False     → {is_sunny}")

    print("\n    Boolean Operations:")
    print(f"    True and False = {True and False}")
    print(f"    True or False = {True or False}")
    print(f"    not True = {not True}")

    print("\n    Comparison Operators (return booleans):")
    x, y = 5, 10
    print(f"    x, y = {x}, {y}")
    print(f"    x == y → {x == y}     (equal)")
    print(f"    x != y → {x != y}      (not equal)")
    print(f"    x < y  → {x < y}      (less than)")
    print(f"    x > y  → {x > y}     (greater than)")
    print(f"    x <= y → {x <= y}      (less or equal)")
    print(f"    x >= y → {x >= y}     (greater or equal)")

    interactive_check("What is (5 > 3) and (2 < 1)?", "False",
                     "5 > 3 is True, but 2 < 1 is False. True and False = False")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Type Conversion
    # =========================================================================
    print_section("7. Type Conversion")

    print("""
    You can convert between types using built-in functions:
    """)

    print("    int()   - Convert to integer")
    print("    float() - Convert to float")
    print("    str()   - Convert to string")
    print("    bool()  - Convert to boolean")

    print("\n    Examples:")
    print(f'    int("42")     → {int("42")}')
    print(f'    float("3.14") → {float("3.14")}')
    print(f'    str(100)      → "{str(100)}"')
    print(f'    int(3.9)      → {int(3.9)}  (truncates, doesn\'t round!)')
    print(f'    bool(0)       → {bool(0)}')
    print(f'    bool(1)       → {bool(1)}')
    print(f'    bool("")      → {bool("")}  (empty string is False)')
    print(f'    bool("hi")    → {bool("hi")}')

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Variable Naming
    # =========================================================================
    print_section("8. Variable Naming Conventions")

    print("""
    Rules for variable names:
    ✓ Can contain letters, numbers, and underscores
    ✓ Must start with a letter or underscore
    ✓ Case-sensitive (age, Age, AGE are different)
    ✗ Cannot be Python keywords (if, for, while, etc.)

    Conventions (PEP 8 style guide):
    ✓ Use snake_case for variables: my_variable
    ✓ Use UPPER_CASE for constants: MAX_VALUE
    ✓ Use descriptive names: user_age, not ua
    """)

    print("    Good names:")
    print("        user_name = 'Alice'")
    print("        total_count = 100")
    print("        is_valid = True")
    print("        MAX_RETRIES = 3")

    print("\n    Bad names:")
    print("        x = 'Alice'        # Not descriptive")
    print("        userName = 'Alice' # camelCase (not Python style)")
    print("        1st_place = 1      # Can't start with number")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY & PRACTICE
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. Variables store values: variable_name = value

    2. Basic types:
       • int: whole numbers (42, -7)
       • float: decimal numbers (3.14)
       • str: text ("hello")
       • bool: True/False
       • None: no value

    3. Use type() to check a value's type

    4. Convert between types: int(), float(), str(), bool()

    5. Use snake_case for variable names

    Next Steps:
    → Complete the exercises in exercises/01_variables_exercises.py
    → Move on to Lesson 2: Control Flow
    """)

    print("\n" + "=" * 60)
    print("  🎉 Congratulations! You've completed Lesson 1!")
    print("=" * 60)

if __name__ == "__main__":
    main()
