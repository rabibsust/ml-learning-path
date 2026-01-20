#!/usr/bin/env python3
"""
=============================================================================
LESSON 4: Data Structures in Python
=============================================================================
Interactive lesson covering lists, tuples, dictionaries, and sets.

Run this file: python 04_data_structures.py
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
    print_section("LESSON 4: Data Structures")

    print("""
    Welcome to Lesson 4!

    Data structures organize and store collections of data.

    In this lesson, you'll learn:
    • Lists - Ordered, mutable sequences
    • Tuples - Ordered, immutable sequences
    • Dictionaries - Key-value pairs
    • Sets - Unordered, unique elements
    • When to use each data structure

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: Lists
    # =========================================================================
    print_section("1. Lists")

    print("""
    Lists are ordered, mutable (changeable) sequences.

    Creating lists:
    """)

    # Different ways to create lists
    empty_list = []
    numbers = [1, 2, 3, 4, 5]
    mixed = [1, "hello", 3.14, True]
    nested = [[1, 2], [3, 4], [5, 6]]

    print(f"    empty_list = []                    → {empty_list}")
    print(f"    numbers = [1, 2, 3, 4, 5]          → {numbers}")
    print(f'    mixed = [1, "hello", 3.14, True]  → {mixed}')
    print(f"    nested = [[1, 2], [3, 4], [5, 6]] → {nested}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: List Indexing and Slicing
    # =========================================================================
    print_section("2. List Indexing and Slicing")

    print("""
    Access elements by index (starting at 0).
    Negative indices count from the end.
    """)

    fruits = ["apple", "banana", "cherry", "date", "elderberry"]
    print(f"    fruits = {fruits}")
    print(f"             Index:   0        1         2       3        4")
    print(f"             Neg:    -5       -4        -3      -2       -1")

    print(f"""
    Indexing:
        fruits[0]   = "{fruits[0]}"      (first element)
        fruits[2]   = "{fruits[2]}"     (third element)
        fruits[-1]  = "{fruits[-1]}"  (last element)
        fruits[-2]  = "{fruits[-2]}"       (second to last)
    """)

    print(f"""
    Slicing [start:stop:step]:
        fruits[1:4]   = {fruits[1:4]}  (index 1 to 3)
        fruits[:3]    = {fruits[:3]}   (first 3)
        fruits[2:]    = {fruits[2:]}   (from index 2)
        fruits[::2]   = {fruits[::2]}  (every 2nd)
        fruits[::-1]  = {fruits[::-1]} (reversed)
    """)

    interactive_check("What is ['a', 'b', 'c', 'd'][1:3]?", "['b', 'c']",
                     "Slicing [1:3] gets indices 1 and 2")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: List Methods
    # =========================================================================
    print_section("3. List Methods")

    print("""
    Lists have many useful methods:
    """)

    numbers = [3, 1, 4, 1, 5]
    print(f"    numbers = {numbers}")

    print("""
    Adding elements:
    """)

    demo = [1, 2, 3]
    print(f"    demo = {demo}")
    demo.append(4)
    print(f"    demo.append(4)     → {demo}")
    demo.insert(1, 10)
    print(f"    demo.insert(1, 10) → {demo}")
    demo.extend([5, 6])
    print(f"    demo.extend([5,6]) → {demo}")

    print("""

    Removing elements:
    """)

    demo = [1, 2, 3, 4, 5, 3]
    print(f"    demo = {demo}")
    demo.remove(3)
    print(f"    demo.remove(3)     → {demo}  (removes first 3)")
    popped = demo.pop()
    print(f"    demo.pop()         → {demo}, returned: {popped}")
    popped = demo.pop(1)
    print(f"    demo.pop(1)        → {demo}, returned: {popped}")

    print("""

    Other useful methods:
    """)

    nums = [3, 1, 4, 1, 5, 9, 2, 6]
    print(f"    nums = {nums}")
    print(f"    len(nums)       = {len(nums)}")
    print(f"    nums.count(1)   = {nums.count(1)}")
    print(f"    nums.index(4)   = {nums.index(4)}")
    print(f"    sorted(nums)    = {sorted(nums)}")
    print(f"    sum(nums)       = {sum(nums)}")
    print(f"    min(nums)       = {min(nums)}")
    print(f"    max(nums)       = {max(nums)}")

    nums_copy = nums.copy()
    nums_copy.sort()
    print(f"    nums.sort()     → {nums_copy} (modifies in place)")
    nums_copy.reverse()
    print(f"    nums.reverse()  → {nums_copy}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: List Comprehensions (Recap)
    # =========================================================================
    print_section("4. List Comprehensions")

    print("""
    List comprehensions create lists concisely.

    Syntax: [expression for item in iterable if condition]
    """)

    # Examples
    squares = [x**2 for x in range(6)]
    print(f"    [x**2 for x in range(6)]")
    print(f"    → {squares}")

    evens = [x for x in range(10) if x % 2 == 0]
    print(f"\n    [x for x in range(10) if x % 2 == 0]")
    print(f"    → {evens}")

    words = ["hello", "world", "python"]
    upper = [w.upper() for w in words]
    print(f"\n    [w.upper() for w in {words}]")
    print(f"    → {upper}")

    # Nested comprehension
    matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
    print(f"\n    [[i*j for j in range(1,4)] for i in range(1,4)]")
    print(f"    → {matrix}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: Tuples
    # =========================================================================
    print_section("5. Tuples")

    print("""
    Tuples are ordered, IMMUTABLE (unchangeable) sequences.
    Use parentheses () or just commas.
    """)

    # Creating tuples
    point = (3, 4)
    rgb = (255, 128, 0)
    single = (42,)  # Note the comma for single-element tuple
    no_parens = 1, 2, 3

    print(f"    point = (3, 4)       → {point}")
    print(f"    rgb = (255, 128, 0)  → {rgb}")
    print(f"    single = (42,)       → {single}  (comma needed!)")
    print(f"    no_parens = 1, 2, 3  → {no_parens}")

    print("""

    Why use tuples over lists?
    ✓ Immutable - Can't be accidentally modified
    ✓ Hashable - Can be used as dictionary keys
    ✓ Faster - Slightly more memory efficient
    ✓ Semantic - Signals "this shouldn't change"
    """)

    print("""
    Tuple unpacking:
    """)

    point = (10, 20)
    x, y = point
    print(f"    point = {point}")
    print(f"    x, y = point → x={x}, y={y}")

    # Swap variables
    a, b = 1, 2
    a, b = b, a
    print(f"\n    Swap: a, b = b, a  (a was 1, b was 2)")
    print(f"    Now: a={a}, b={b}")

    interactive_check("Can you do: point = (1, 2); point[0] = 5?", "no",
                     "Tuples are immutable - you can't change their elements")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Named Tuples
    # =========================================================================
    print_section("6. Named Tuples")

    print("""
    Named tuples are tuples with named fields.
    More readable than regular tuples.
    """)

    from collections import namedtuple

    print("""
    from collections import namedtuple

    Point = namedtuple('Point', ['x', 'y'])
    p = Point(3, 4)

    print(p.x)      # 3 (access by name)
    print(p[0])     # 3 (access by index)
    """)

    Point = namedtuple('Point', ['x', 'y'])
    p = Point(3, 4)

    print(f"    p = Point(3, 4)")
    print(f"    p.x = {p.x}")
    print(f"    p.y = {p.y}")
    print(f"    p[0] = {p[0]}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Dictionaries
    # =========================================================================
    print_section("7. Dictionaries")

    print("""
    Dictionaries store key-value pairs.
    Keys must be immutable (strings, numbers, tuples).
    Values can be anything.
    """)

    # Creating dictionaries
    empty_dict = {}
    person = {"name": "Alice", "age": 25, "city": "NYC"}
    from_tuples = dict([("a", 1), ("b", 2)])

    print(f"    empty_dict = {{}}")
    print(f'    person = {{"name": "Alice", "age": 25, "city": "NYC"}}')
    print(f"    from_tuples = dict([('a', 1), ('b', 2)]) → {from_tuples}")

    print(f"""

    Accessing values:
        person["name"]       = "{person["name"]}"
        person["age"]        = {person["age"]}
        person.get("email")  = {person.get("email")}  (returns None if missing)
        person.get("email", "N/A") = "{person.get("email", "N/A")}"  (default value)
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Dictionary Methods
    # =========================================================================
    print_section("8. Dictionary Methods")

    print("""
    Modifying dictionaries:
    """)

    person = {"name": "Alice", "age": 25}
    print(f"    person = {person}")

    person["email"] = "alice@example.com"
    print(f'    person["email"] = "alice@example.com"')
    print(f"    → {person}")

    person.update({"age": 26, "city": "LA"})
    print(f'    person.update({{"age": 26, "city": "LA"}})')
    print(f"    → {person}")

    print("""

    Dictionary methods:
    """)

    data = {"a": 1, "b": 2, "c": 3}
    print(f"    data = {data}")
    print(f"    data.keys()   = {list(data.keys())}")
    print(f"    data.values() = {list(data.values())}")
    print(f"    data.items()  = {list(data.items())}")
    print(f'    "a" in data   = {"a" in data}')
    print(f'    "z" in data   = {"z" in data}')

    print("""

    Iterating over dictionaries:
    """)

    print("""
    for key in data:
        print(key, data[key])

    for key, value in data.items():
        print(f"{key}: {value}")
    """)

    print("    Output:")
    for key, value in data.items():
        print(f"        {key}: {value}")

    interactive_check('What is {"a": 1, "b": 2}.get("c", 0)?', "0",
                     "Key 'c' doesn't exist, so it returns the default value 0")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Dictionary Comprehensions
    # =========================================================================
    print_section("9. Dictionary Comprehensions")

    print("""
    Create dictionaries concisely:

    Syntax: {key: value for item in iterable if condition}
    """)

    squares = {x: x**2 for x in range(6)}
    print(f"    {{x: x**2 for x in range(6)}}")
    print(f"    → {squares}")

    words = ["hello", "world", "python"]
    lengths = {word: len(word) for word in words}
    print(f"\n    {{word: len(word) for word in {words}}}")
    print(f"    → {lengths}")

    # Filtering
    nums = {"a": 1, "b": 2, "c": 3, "d": 4}
    evens = {k: v for k, v in nums.items() if v % 2 == 0}
    print(f"\n    nums = {nums}")
    print(f"    {{k: v for k, v in nums.items() if v % 2 == 0}}")
    print(f"    → {evens}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Sets
    # =========================================================================
    print_section("10. Sets")

    print("""
    Sets are unordered collections of UNIQUE elements.
    No duplicates allowed!
    """)

    # Creating sets
    empty_set = set()  # Note: {} creates empty dict, not set!
    numbers = {1, 2, 3, 4, 5}
    from_list = set([1, 2, 2, 3, 3, 3])  # Duplicates removed

    print(f"    empty_set = set()            → {empty_set}")
    print(f"    numbers = {{1, 2, 3, 4, 5}}    → {numbers}")
    print(f"    set([1, 2, 2, 3, 3, 3])      → {from_list}  (duplicates removed!)")

    print("""

    Set operations:
    """)

    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}

    print(f"    a = {a}")
    print(f"    b = {b}")
    print(f"    a | b (union)        = {a | b}")
    print(f"    a & b (intersection) = {a & b}")
    print(f"    a - b (difference)   = {a - b}")
    print(f"    a ^ b (symmetric diff) = {a ^ b}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 11: Set Methods
    # =========================================================================
    print_section("11. Set Methods")

    print("""
    Modifying sets:
    """)

    s = {1, 2, 3}
    print(f"    s = {s}")

    s.add(4)
    print(f"    s.add(4)       → {s}")

    s.update([5, 6])
    print(f"    s.update([5,6]) → {s}")

    s.remove(1)  # Raises error if not found
    print(f"    s.remove(1)    → {s}")

    s.discard(10)  # No error if not found
    print(f"    s.discard(10)  → {s}  (no error)")

    print("""

    Set testing:
    """)

    print(f"    3 in s         = {3 in s}")
    print(f"    10 in s        = {10 in s}")
    print(f"    {{2, 3}}.issubset(s)   = {({2, 3}).issubset(s)}")
    print(f"    s.issuperset({{2, 3}}) = {s.issuperset({2, 3})}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 12: Choosing the Right Data Structure
    # =========================================================================
    print_section("12. Choosing the Right Data Structure")

    print("""
    ┌─────────────┬───────────────────────────────────────────────┐
    │ Use         │ When you need...                              │
    ├─────────────┼───────────────────────────────────────────────┤
    │ List        │ Ordered collection, may have duplicates       │
    │             │ Need to add/remove/modify elements            │
    │             │ Access by index                               │
    ├─────────────┼───────────────────────────────────────────────┤
    │ Tuple       │ Ordered collection that shouldn't change      │
    │             │ Return multiple values from function          │
    │             │ Dictionary keys (hashable)                    │
    ├─────────────┼───────────────────────────────────────────────┤
    │ Dictionary  │ Key-value associations                        │
    │             │ Fast lookup by key                            │
    │             │ Counting, grouping, mapping                   │
    ├─────────────┼───────────────────────────────────────────────┤
    │ Set         │ Unique elements only                          │
    │             │ Fast membership testing                       │
    │             │ Set operations (union, intersection)          │
    └─────────────┴───────────────────────────────────────────────┘

    Examples:
    """)

    print("""
    # Shopping cart (order matters, duplicates allowed)
    cart = ["apple", "banana", "apple", "milk"]

    # Coordinates (fixed structure)
    location = (37.7749, -122.4194)

    # User profile (key-value data)
    user = {"name": "Alice", "email": "alice@example.com"}

    # Unique tags (no duplicates needed)
    tags = {"python", "programming", "tutorial"}

    # Counting occurrences
    from collections import Counter
    word_counts = Counter(["apple", "banana", "apple", "cherry"])
    # → Counter({'apple': 2, 'banana': 1, 'cherry': 1})
    """)

    interactive_check(
        "Which data structure would you use for unique email addresses?",
        "set",
        "Sets automatically handle uniqueness")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. Lists []:
       • Ordered, mutable, allows duplicates
       • Methods: append, insert, remove, pop, sort
       • Indexing: list[0], list[-1], list[1:3]

    2. Tuples ():
       • Ordered, immutable, allows duplicates
       • Use for fixed collections
       • Can be dictionary keys

    3. Dictionaries {}:
       • Key-value pairs
       • Keys must be immutable
       • Methods: get, keys, values, items
       • O(1) lookup by key

    4. Sets {}:
       • Unordered, unique elements only
       • Operations: union |, intersection &, difference -
       • O(1) membership testing

    5. Comprehensions:
       • [expr for x in iter if cond]  # list
       • {key: val for x in iter}      # dict
       • {expr for x in iter}          # set

    Next Steps:
    → Complete exercises/04_data_structures_exercises.py
    → Work on projects/data_analyzer/
    → Move on to Advanced Python!
    """)

    print("\n" + "=" * 60)
    print("  🎉 Congratulations! You've completed Lesson 4!")
    print("=" * 60)

if __name__ == "__main__":
    main()
