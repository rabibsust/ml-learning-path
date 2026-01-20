#!/usr/bin/env python3
"""
=============================================================================
ADVANCED PYTHON - LESSON 2: Decorators
=============================================================================
Interactive lesson covering decorators, closures, and metaprogramming.

Run this file: python 02_decorators.py
=============================================================================
"""

import time
import functools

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
    print_section("ADVANCED LESSON 2: Decorators")

    print("""
    Welcome to the Decorators lesson!

    Decorators are one of Python's most powerful features.
    They modify or enhance functions without changing their code.

    In this lesson, you'll learn:
    • Functions as first-class objects
    • Closures
    • Basic decorators
    • Decorators with arguments
    • functools.wraps
    • Class decorators
    • Built-in decorators
    • Practical decorator examples

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: Functions as First-Class Objects
    # =========================================================================
    print_section("1. Functions as First-Class Objects")

    print("""
    In Python, functions are objects. They can be:
    • Assigned to variables
    • Passed as arguments
    • Returned from other functions
    • Stored in data structures

    This is the foundation of decorators!
    """)

    def greet(name):
        return f"Hello, {name}!"

    # Assign to variable
    say_hello = greet

    print("    def greet(name):")
    print('        return f"Hello, {name}!"')
    print()
    print("    # Assign function to variable")
    print("    say_hello = greet")
    print(f'    say_hello("Alice") → "{say_hello("Alice")}"')

    # Pass as argument
    def apply_func(func, value):
        return func(value)

    print()
    print("    # Pass function as argument")
    print("    def apply_func(func, value):")
    print("        return func(value)")
    print(f'    apply_func(greet, "Bob") → "{apply_func(greet, "Bob")}"')

    # Return from function
    def get_greeter():
        def inner_greet(name):
            return f"Hi, {name}!"
        return inner_greet

    my_greeter = get_greeter()
    print()
    print("    # Return function from function")
    print("    def get_greeter():")
    print("        def inner_greet(name):")
    print('            return f"Hi, {name}!"')
    print("        return inner_greet")
    print(f'    my_greeter = get_greeter()')
    print(f'    my_greeter("Charlie") → "{my_greeter("Charlie")}"')

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: Closures
    # =========================================================================
    print_section("2. Closures")

    print("""
    A closure is a function that "remembers" values from its enclosing scope,
    even after that scope has finished executing.

    Example:
    """)

    def make_multiplier(factor):
        """Return a function that multiplies by factor"""
        def multiplier(x):
            return x * factor  # 'factor' is "closed over"
        return multiplier

    double = make_multiplier(2)
    triple = make_multiplier(3)

    print("""
    def make_multiplier(factor):
        def multiplier(x):
            return x * factor  # 'factor' is remembered
        return multiplier

    double = make_multiplier(2)
    triple = make_multiplier(3)
    """)

    print(f"    double(5) → {double(5)}")
    print(f"    triple(5) → {triple(5)}")
    print(f"    double(10) → {double(10)}")

    print("""

    Why does this work?
    • The inner function 'multiplier' references 'factor' from the outer scope
    • Python "closes over" this variable, keeping it alive
    • Each call to make_multiplier creates a new closure with its own 'factor'
    """)

    interactive_check("In a closure, what does the inner function 'remember'?",
                     "variables from enclosing scope",
                     "The closure captures variables from the outer function")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Basic Decorators
    # =========================================================================
    print_section("3. Basic Decorators")

    print("""
    A decorator is a function that takes a function and returns a new function.

    The @decorator syntax is syntactic sugar for:
        func = decorator(func)

    Example - A simple logging decorator:
    """)

    def log_call(func):
        """Decorator that logs function calls"""
        def wrapper(*args, **kwargs):
            print(f"    [LOG] Calling {func.__name__}")
            result = func(*args, **kwargs)
            print(f"    [LOG] {func.__name__} returned {result}")
            return result
        return wrapper

    @log_call
    def add(a, b):
        return a + b

    print("""
    def log_call(func):
        def wrapper(*args, **kwargs):
            print(f"Calling {func.__name__}")
            result = func(*args, **kwargs)
            print(f"{func.__name__} returned {result}")
            return result
        return wrapper

    @log_call
    def add(a, b):
        return a + b

    # This is equivalent to: add = log_call(add)
    """)

    print("\n    add(3, 5):")
    result = add(3, 5)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Decorator with Arguments
    # =========================================================================
    print_section("4. Decorators with Arguments")

    print("""
    To pass arguments to a decorator, add another layer of functions.

    Structure:
        def decorator_with_args(arg1, arg2):
            def decorator(func):
                def wrapper(*args, **kwargs):
                    # Use arg1, arg2 here
                    return func(*args, **kwargs)
                return wrapper
            return decorator

    Example - Repeat decorator:
    """)

    def repeat(times):
        """Decorator that repeats a function call"""
        def decorator(func):
            def wrapper(*args, **kwargs):
                result = None
                for _ in range(times):
                    result = func(*args, **kwargs)
                return result
            return wrapper
        return decorator

    @repeat(times=3)
    def say_hello():
        print("        Hello!")
        return "done"

    print("""
    def repeat(times):
        def decorator(func):
            def wrapper(*args, **kwargs):
                for _ in range(times):
                    result = func(*args, **kwargs)
                return result
            return wrapper
        return decorator

    @repeat(times=3)
    def say_hello():
        print("Hello!")
    """)

    print("\n    say_hello():")
    say_hello()

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: functools.wraps
    # =========================================================================
    print_section("5. Preserving Function Metadata with functools.wraps")

    print("""
    Problem: Decorators replace the original function, losing metadata.

    Without @functools.wraps:
    """)

    def bad_decorator(func):
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper

    @bad_decorator
    def my_func():
        """This is my_func's docstring"""
        pass

    print(f'    @bad_decorator')
    print(f'    def my_func():')
    print(f'        """This is my_func\'s docstring"""')
    print(f'        pass')
    print()
    print(f'    my_func.__name__ → "{my_func.__name__}"  (Wrong! Should be "my_func")')
    print(f'    my_func.__doc__  → {my_func.__doc__}  (Lost!)')

    print("""

    Solution: Use @functools.wraps to preserve metadata:
    """)

    def good_decorator(func):
        @functools.wraps(func)  # Preserves metadata
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper

    @good_decorator
    def my_good_func():
        """This is my_good_func's docstring"""
        pass

    print(f'    def good_decorator(func):')
    print(f'        @functools.wraps(func)  # <- Add this!')
    print(f'        def wrapper(*args, **kwargs):')
    print(f'            return func(*args, **kwargs)')
    print(f'        return wrapper')
    print()
    print(f'    my_good_func.__name__ → "{my_good_func.__name__}"')
    print(f'    my_good_func.__doc__  → "{my_good_func.__doc__}"')

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Practical Decorator Examples
    # =========================================================================
    print_section("6. Practical Decorator Examples")

    print("""
    Let's look at some real-world decorator patterns:

    1. TIMING DECORATOR - Measure execution time
    """)

    def timer(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start = time.perf_counter()
            result = func(*args, **kwargs)
            end = time.perf_counter()
            print(f"        {func.__name__} took {end - start:.4f} seconds")
            return result
        return wrapper

    @timer
    def slow_function():
        time.sleep(0.1)
        return "done"

    print("""
    def timer(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start = time.perf_counter()
            result = func(*args, **kwargs)
            end = time.perf_counter()
            print(f"{func.__name__} took {end - start:.4f} seconds")
            return result
        return wrapper

    @timer
    def slow_function():
        time.sleep(0.1)
    """)

    print("\n    slow_function():")
    slow_function()

    print("""

    2. MEMOIZATION - Cache function results
    """)

    def memoize(func):
        cache = {}
        @functools.wraps(func)
        def wrapper(*args):
            if args not in cache:
                cache[args] = func(*args)
            return cache[args]
        return wrapper

    @memoize
    def fibonacci(n):
        if n < 2:
            return n
        return fibonacci(n - 1) + fibonacci(n - 2)

    print("""
    def memoize(func):
        cache = {}
        @functools.wraps(func)
        def wrapper(*args):
            if args not in cache:
                cache[args] = func(*args)
            return cache[args]
        return wrapper

    @memoize
    def fibonacci(n):
        if n < 2: return n
        return fibonacci(n - 1) + fibonacci(n - 2)
    """)

    print(f"    fibonacci(30) → {fibonacci(30)}  (fast with memoization!)")

    print("""

    Note: Python has @functools.lru_cache for built-in memoization:

    from functools import lru_cache

    @lru_cache(maxsize=128)
    def fibonacci(n):
        ...
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: More Practical Decorators
    # =========================================================================
    print_section("7. More Practical Decorators")

    print("""
    3. RETRY DECORATOR - Retry on failure
    """)

    def retry(max_attempts=3, delay=1):
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                for attempt in range(1, max_attempts + 1):
                    try:
                        return func(*args, **kwargs)
                    except Exception as e:
                        print(f"        Attempt {attempt} failed: {e}")
                        if attempt < max_attempts:
                            time.sleep(delay)
                raise Exception(f"All {max_attempts} attempts failed")
            return wrapper
        return decorator

    print("""
    def retry(max_attempts=3, delay=1):
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                for attempt in range(1, max_attempts + 1):
                    try:
                        return func(*args, **kwargs)
                    except Exception as e:
                        print(f"Attempt {attempt} failed: {e}")
                        if attempt < max_attempts:
                            time.sleep(delay)
                raise Exception(f"All {max_attempts} attempts failed")
            return wrapper
        return decorator

    @retry(max_attempts=3, delay=0.1)
    def unreliable_function():
        # Might fail randomly
        ...
    """)

    print("""

    4. VALIDATE ARGUMENTS DECORATOR
    """)

    def validate_types(**type_hints):
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                # Check positional args
                import inspect
                sig = inspect.signature(func)
                params = list(sig.parameters.keys())
                for i, arg in enumerate(args):
                    param_name = params[i]
                    if param_name in type_hints:
                        expected = type_hints[param_name]
                        if not isinstance(arg, expected):
                            raise TypeError(
                                f"{param_name} must be {expected.__name__}"
                            )
                return func(*args, **kwargs)
            return wrapper
        return decorator

    @validate_types(a=int, b=int)
    def add_numbers(a, b):
        return a + b

    print("""
    @validate_types(a=int, b=int)
    def add_numbers(a, b):
        return a + b

    add_numbers(1, 2)   # OK
    add_numbers("1", 2) # TypeError!
    """)

    print(f'    add_numbers(1, 2) → {add_numbers(1, 2)}')

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Class Decorators
    # =========================================================================
    print_section("8. Class Decorators")

    print("""
    Decorators can also be applied to classes.

    Example - Singleton pattern:
    """)

    def singleton(cls):
        """Ensure only one instance of a class exists"""
        instances = {}
        @functools.wraps(cls)
        def get_instance(*args, **kwargs):
            if cls not in instances:
                instances[cls] = cls(*args, **kwargs)
            return instances[cls]
        return get_instance

    @singleton
    class Database:
        def __init__(self, url):
            self.url = url
            print(f"        Connecting to {url}")

    print("""
    def singleton(cls):
        instances = {}
        def get_instance(*args, **kwargs):
            if cls not in instances:
                instances[cls] = cls(*args, **kwargs)
            return instances[cls]
        return get_instance

    @singleton
    class Database:
        def __init__(self, url):
            self.url = url
            print(f"Connecting to {url}")
    """)

    print("\n    db1 = Database('localhost')")
    db1 = Database('localhost')
    print("    db2 = Database('localhost')  # No new connection!")
    db2 = Database('localhost')
    print(f"    db1 is db2 → {db1 is db2}  (same instance)")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Built-in Decorators
    # =========================================================================
    print_section("9. Built-in Decorators")

    print("""
    Python provides several built-in decorators:

    ┌────────────────────┬─────────────────────────────────────┐
    │ Decorator          │ Purpose                             │
    ├────────────────────┼─────────────────────────────────────┤
    │ @property          │ Define getter for attribute         │
    │ @classmethod       │ Method that receives class, not self│
    │ @staticmethod      │ Method with no self or cls          │
    │ @functools.wraps   │ Preserve function metadata          │
    │ @functools.lru_cache│ Memoization with LRU eviction      │
    │ @dataclass         │ Auto-generate class boilerplate     │
    │ @abstractmethod    │ Mark method as abstract (ABC)       │
    └────────────────────┴─────────────────────────────────────┘
    """)

    print("""
    @functools.lru_cache example:
    """)

    @functools.lru_cache(maxsize=128)
    def expensive_computation(n):
        time.sleep(0.01)  # Simulate expensive work
        return n * n

    print("""
    @functools.lru_cache(maxsize=128)
    def expensive_computation(n):
        time.sleep(0.01)  # Simulate expensive work
        return n * n
    """)

    # First call - slow
    start = time.perf_counter()
    expensive_computation(100)
    first_time = time.perf_counter() - start

    # Second call - fast (cached)
    start = time.perf_counter()
    expensive_computation(100)
    second_time = time.perf_counter() - start

    print(f"    First call:  {first_time:.4f}s")
    print(f"    Second call: {second_time:.6f}s (cached!)")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Stacking Decorators
    # =========================================================================
    print_section("10. Stacking Decorators")

    print("""
    Multiple decorators can be applied to a single function.
    They're applied bottom-up (closest to function first).

    Example:
    """)

    def decorator_a(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print("        A: before")
            result = func(*args, **kwargs)
            print("        A: after")
            return result
        return wrapper

    def decorator_b(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print("        B: before")
            result = func(*args, **kwargs)
            print("        B: after")
            return result
        return wrapper

    @decorator_a
    @decorator_b
    def my_function():
        print("        Function executing")
        return "done"

    print("""
    @decorator_a
    @decorator_b
    def my_function():
        print("Function executing")

    # This is equivalent to:
    # my_function = decorator_a(decorator_b(my_function))
    """)

    print("\n    my_function():")
    my_function()

    print("""

    Order matters! The output shows:
    • A's "before" runs first (outermost)
    • B's "before" runs second
    • Function executes
    • B's "after" runs
    • A's "after" runs last
    """)

    interactive_check(
        "In @dec1 @dec2 def f(), which decorator wraps the function first?",
        "dec2",
        "Decorators are applied bottom-up, so dec2 is applied first"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. Functions are First-Class Objects:
       • Can be assigned, passed, returned

    2. Closures:
       • Inner functions that remember outer scope variables

    3. Basic Decorator Pattern:
       def decorator(func):
           @functools.wraps(func)
           def wrapper(*args, **kwargs):
               # Before
               result = func(*args, **kwargs)
               # After
               return result
           return wrapper

    4. Decorator with Arguments:
       def decorator_with_args(arg):
           def decorator(func):
               @functools.wraps(func)
               def wrapper(*args, **kwargs):
                   return func(*args, **kwargs)
               return wrapper
           return decorator

    5. Always use @functools.wraps to preserve metadata

    6. Common Use Cases:
       • Logging, timing, caching
       • Authentication, validation
       • Retry logic, rate limiting

    Next Steps:
    → Complete exercises/02_decorator_exercises.py
    → Move on to Lesson 3: Memory Management
    """)

    print("\n" + "=" * 60)
    print("  🎉 Congratulations! You've completed Advanced Lesson 2!")
    print("=" * 60)

if __name__ == "__main__":
    main()
