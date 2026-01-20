#!/usr/bin/env python3
"""
=============================================================================
LESSON 3: Functions in Python
=============================================================================
Interactive lesson covering function definition, parameters, and scope.

Run this file: python 03_functions.py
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
    print_section("LESSON 3: Functions")

    print("""
    Welcome to Lesson 3!

    Functions are reusable blocks of code that perform specific tasks.

    In this lesson, you'll learn:
    • Defining and calling functions
    • Parameters and arguments
    • Return values
    • Default and keyword arguments
    • *args and **kwargs
    • Variable scope
    • Lambda functions
    • Docstrings

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: Defining Functions
    # =========================================================================
    print_section("1. Defining Functions")

    print("""
    A function is defined using the 'def' keyword.

    Syntax:
        def function_name(parameters):
            '''Docstring (optional)'''
            # function body
            return value  # optional

    Example:
    """)

    print("""
    def greet():
        print("Hello, World!")

    greet()  # Call the function
    """)

    def greet():
        print("Hello, World!")

    print("    Output: ", end="")
    greet()

    print("""

    Why use functions?
    ✓ Reusability - Write once, use many times
    ✓ Organization - Break code into logical pieces
    ✓ Maintainability - Fix bugs in one place
    ✓ Abstraction - Hide complex details
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: Parameters and Arguments
    # =========================================================================
    print_section("2. Parameters and Arguments")

    print("""
    Parameters are variables in the function definition.
    Arguments are values passed when calling the function.

    Example:
    """)

    print("""
    def greet_person(name):    # 'name' is a parameter
        print(f"Hello, {name}!")

    greet_person("Alice")      # "Alice" is an argument
    greet_person("Bob")
    """)

    def greet_person(name):
        print(f"Hello, {name}!")

    print("    Output:")
    print("        ", end="")
    greet_person("Alice")
    print("        ", end="")
    greet_person("Bob")

    print("""

    Multiple parameters:
    """)

    print("""
    def add(a, b):
        return a + b

    result = add(3, 5)
    print(result)  # 8
    """)

    def add(a, b):
        return a + b

    print(f"    add(3, 5) = {add(3, 5)}")
    print(f"    add(10, 20) = {add(10, 20)}")

    interactive_check("If def multiply(x, y): return x * y, what is multiply(4, 3)?", "12")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Return Values
    # =========================================================================
    print_section("3. Return Values")

    print("""
    The 'return' statement sends a value back to the caller.

    Without return, functions return None by default.
    """)

    print("""
    def square(n):
        return n ** 2

    result = square(5)
    print(result)  # 25
    """)

    def square(n):
        return n ** 2

    print(f"    square(5) = {square(5)}")
    print(f"    square(12) = {square(12)}")

    print("""

    Multiple return values (using tuples):
    """)

    print("""
    def min_max(numbers):
        return min(numbers), max(numbers)

    smallest, largest = min_max([3, 1, 4, 1, 5, 9])
    """)

    def min_max(numbers):
        return min(numbers), max(numbers)

    smallest, largest = min_max([3, 1, 4, 1, 5, 9])
    print(f"    smallest = {smallest}, largest = {largest}")

    print("""

    Early return (exit function early):
    """)

    print("""
    def divide(a, b):
        if b == 0:
            return None  # Early return for error case
        return a / b
    """)

    def divide(a, b):
        if b == 0:
            return None
        return a / b

    print(f"    divide(10, 2) = {divide(10, 2)}")
    print(f"    divide(10, 0) = {divide(10, 0)}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Default Arguments
    # =========================================================================
    print_section("4. Default Arguments")

    print("""
    Parameters can have default values.

    Syntax:
        def function(param=default_value):

    Example:
    """)

    print("""
    def greet(name, greeting="Hello"):
        print(f"{greeting}, {name}!")

    greet("Alice")              # Uses default greeting
    greet("Bob", "Hi")          # Overrides default
    greet("Charlie", "Hey")
    """)

    def greet(name, greeting="Hello"):
        print(f"{greeting}, {name}!")

    print("    Output:")
    print("        ", end="")
    greet("Alice")
    print("        ", end="")
    greet("Bob", "Hi")
    print("        ", end="")
    greet("Charlie", "Hey")

    print("""

    ⚠️  IMPORTANT: Default arguments must come AFTER non-default arguments!

    ✓ def func(a, b, c=1)      # OK
    ✗ def func(a, b=1, c)      # SyntaxError!
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: Keyword Arguments
    # =========================================================================
    print_section("5. Keyword Arguments")

    print("""
    You can pass arguments by name (keyword) instead of position.

    This improves readability and allows any order.
    """)

    print("""
    def describe_pet(name, animal_type, age):
        print(f"{name} is a {age}-year-old {animal_type}")

    # Positional arguments (order matters):
    describe_pet("Max", "dog", 5)

    # Keyword arguments (order doesn't matter):
    describe_pet(age=3, name="Whiskers", animal_type="cat")
    """)

    def describe_pet(name, animal_type, age):
        print(f"{name} is a {age}-year-old {animal_type}")

    print("    Output:")
    print("        ", end="")
    describe_pet("Max", "dog", 5)
    print("        ", end="")
    describe_pet(age=3, name="Whiskers", animal_type="cat")

    print("""

    Mixing positional and keyword arguments:
    ⚠️  Positional arguments must come BEFORE keyword arguments!

    ✓ describe_pet("Buddy", animal_type="dog", age=2)
    ✗ describe_pet(name="Buddy", "dog", 2)  # SyntaxError!
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: *args and **kwargs
    # =========================================================================
    print_section("6. *args and **kwargs")

    print("""
    Sometimes you want a function to accept any number of arguments.

    *args   - Captures extra positional arguments as a tuple
    **kwargs - Captures extra keyword arguments as a dictionary
    """)

    print("""
    def sum_all(*args):
        '''Sum any number of arguments'''
        return sum(args)

    print(sum_all(1, 2, 3))         # 6
    print(sum_all(1, 2, 3, 4, 5))   # 15
    """)

    def sum_all(*args):
        return sum(args)

    print(f"    sum_all(1, 2, 3) = {sum_all(1, 2, 3)}")
    print(f"    sum_all(1, 2, 3, 4, 5) = {sum_all(1, 2, 3, 4, 5)}")

    print("""

    **kwargs example:
    """)

    print("""
    def print_info(**kwargs):
        for key, value in kwargs.items():
            print(f"{key}: {value}")

    print_info(name="Alice", age=25, city="NYC")
    """)

    def print_info(**kwargs):
        for key, value in kwargs.items():
            print(f"        {key}: {value}")

    print("    Output:")
    print_info(name="Alice", age=25, city="NYC")

    print("""

    Combining them:

    def flexible(a, b, *args, **kwargs):
        # a and b are required
        # *args captures additional positional args
        # **kwargs captures additional keyword args
        pass
    """)

    interactive_check("In def func(*args), what type is args?", "tuple",
                     "*args collects positional arguments into a tuple")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Variable Scope
    # =========================================================================
    print_section("7. Variable Scope")

    print("""
    Scope determines where a variable can be accessed.

    ┌──────────────┬────────────────────────────────────────┐
    │ Scope        │ Description                            │
    ├──────────────┼────────────────────────────────────────┤
    │ Local        │ Inside a function, accessible only     │
    │              │ within that function                   │
    │ Global       │ Defined at module level, accessible    │
    │              │ everywhere                             │
    │ Enclosing    │ In outer function (for nested funcs)   │
    │ Built-in     │ Python's built-in names (len, print)   │
    └──────────────┴────────────────────────────────────────┘
    """)

    print("""
    Example - Local vs Global:
    """)

    global_var = "I'm global"

    def my_function():
        local_var = "I'm local"
        print(f"Inside function: {local_var}")
        print(f"Inside function: {global_var}")  # Can read global

    print(f'    global_var = "I\'m global"')
    print("""
    def my_function():
        local_var = "I'm local"
        print(local_var)   # Works
        print(global_var)  # Works - can read global

    my_function()
    print(local_var)       # ERROR - local_var doesn't exist here!
    """)

    print("""
    Using 'global' keyword to modify global variables:
    """)

    print("""
    counter = 0

    def increment():
        global counter      # Declare we want to modify global
        counter += 1

    increment()
    print(counter)  # 1
    """)

    counter = 0
    def increment():
        global counter
        counter += 1

    increment()
    increment()
    print(f"    After two increments: counter = {counter}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Lambda Functions
    # =========================================================================
    print_section("8. Lambda Functions")

    print("""
    Lambda functions are small, anonymous functions.

    Syntax:
        lambda parameters: expression

    They can only contain a single expression (no statements).
    """)

    print("""
    # Regular function:
    def square(x):
        return x ** 2

    # Equivalent lambda:
    square = lambda x: x ** 2
    """)

    square = lambda x: x ** 2
    print(f"    square = lambda x: x ** 2")
    print(f"    square(5) = {square(5)}")

    print("""

    Common use: with map(), filter(), sorted()
    """)

    numbers = [3, 1, 4, 1, 5, 9, 2, 6]
    print(f"    numbers = {numbers}")

    # sorted with key
    sorted_nums = sorted(numbers)
    print(f"    sorted(numbers) = {sorted_nums}")

    # Using lambda with sorted
    words = ["apple", "pie", "banana", "kiwi"]
    sorted_by_length = sorted(words, key=lambda x: len(x))
    print(f"\n    words = {words}")
    print(f"    sorted(words, key=lambda x: len(x)) = {sorted_by_length}")

    # Using lambda with map
    doubled = list(map(lambda x: x * 2, [1, 2, 3, 4]))
    print(f"\n    list(map(lambda x: x * 2, [1, 2, 3, 4])) = {doubled}")

    # Using lambda with filter
    evens = list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5, 6]))
    print(f"    list(filter(lambda x: x % 2 == 0, [1,2,3,4,5,6])) = {evens}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Docstrings
    # =========================================================================
    print_section("9. Docstrings")

    print("""
    Docstrings document what a function does.

    Use triple quotes, placed immediately after the function definition.
    """)

    print('''
    def calculate_area(length, width):
        """
        Calculate the area of a rectangle.

        Parameters:
            length (float): The length of the rectangle
            width (float): The width of the rectangle

        Returns:
            float: The area of the rectangle

        Example:
            >>> calculate_area(5, 3)
            15
        """
        return length * width
    ''')

    def calculate_area(length, width):
        """
        Calculate the area of a rectangle.

        Parameters:
            length (float): The length of the rectangle
            width (float): The width of the rectangle

        Returns:
            float: The area of the rectangle
        """
        return length * width

    print("    Access docstring with __doc__ or help():")
    print(f"    calculate_area.__doc__ = {calculate_area.__doc__[:50]}...")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Type Hints
    # =========================================================================
    print_section("10. Type Hints (Python 3.5+)")

    print("""
    Type hints document expected types (but don't enforce them).

    Syntax:
        def function(param: type) -> return_type:
    """)

    print("""
    def add_numbers(a: int, b: int) -> int:
        '''Add two integers'''
        return a + b

    def greet(name: str, times: int = 1) -> str:
        '''Return a greeting string'''
        return f"Hello, {name}! " * times

    def process_items(items: list[str]) -> dict[str, int]:
        '''Count items'''
        return {item: len(item) for item in items}
    """)

    def add_numbers(a: int, b: int) -> int:
        return a + b

    def greet(name: str, times: int = 1) -> str:
        return f"Hello, {name}! " * times

    print(f"    add_numbers(3, 5) = {add_numbers(3, 5)}")
    print(f'    greet("World", 2) = "{greet("World", 2)}"')

    print("""

    Benefits of type hints:
    ✓ Better documentation
    ✓ IDE autocomplete and error detection
    ✓ Tools like mypy can check for type errors
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 11: Nested Functions and Closures
    # =========================================================================
    print_section("11. Nested Functions and Closures")

    print("""
    Functions can be defined inside other functions.

    Inner functions can access variables from the outer function.
    This is called a "closure".
    """)

    print("""
    def make_multiplier(factor):
        '''Return a function that multiplies by factor'''
        def multiplier(x):
            return x * factor
        return multiplier

    double = make_multiplier(2)
    triple = make_multiplier(3)

    print(double(5))   # 10
    print(triple(5))   # 15
    """)

    def make_multiplier(factor):
        def multiplier(x):
            return x * factor
        return multiplier

    double = make_multiplier(2)
    triple = make_multiplier(3)

    print(f"    double = make_multiplier(2)")
    print(f"    triple = make_multiplier(3)")
    print(f"    double(5) = {double(5)}")
    print(f"    triple(5) = {triple(5)}")

    interactive_check("If quad = make_multiplier(4), what is quad(10)?", "40")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. Function Definition:
       def function_name(parameters):
           return value

    2. Parameters:
       • Positional: func(a, b)
       • Default: func(a, b=10)
       • Keyword: func(a=1, b=2)
       • *args: Variable positional args
       • **kwargs: Variable keyword args

    3. Return:
       • Returns a value to the caller
       • Can return multiple values (tuple)
       • Functions without return give None

    4. Scope:
       • Local: Inside function
       • Global: Module level
       • Use 'global' to modify global vars

    5. Lambda:
       lambda x: expression
       Quick, anonymous functions

    6. Best Practices:
       • Use descriptive names
       • Write docstrings
       • Use type hints
       • Keep functions small and focused

    Next Steps:
    → Complete exercises/03_functions_exercises.py
    → Move on to Lesson 4: Data Structures
    """)

    print("\n" + "=" * 60)
    print("  🎉 Congratulations! You've completed Lesson 3!")
    print("=" * 60)

if __name__ == "__main__":
    main()
