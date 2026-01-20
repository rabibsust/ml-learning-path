#!/usr/bin/env python3
"""
=============================================================================
ADVANCED PYTHON - LESSON 3: Memory Management
=============================================================================
Interactive lesson covering memory management, garbage collection, and
optimization techniques in Python.

Run this file: python 03_memory_management.py
=============================================================================
"""

import sys
import gc
import weakref
from collections import deque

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
    print_section("ADVANCED LESSON 3: Memory Management")

    print("""
    Welcome to Memory Management!

    Understanding how Python manages memory is crucial for writing
    efficient code and avoiding memory leaks.

    In this lesson, you'll learn:
    • How Python stores objects in memory
    • Reference counting
    • Garbage collection
    • Memory profiling
    • Common memory pitfalls
    • Optimization techniques
    • Weak references

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: Python Memory Model
    # =========================================================================
    print_section("1. Python Memory Model")

    print("""
    In Python, everything is an object stored in memory (the heap).

    When you write:
        x = 42

    Python:
    1. Creates an integer object (42) in memory
    2. Creates a name 'x' that references that object

    Key concept: Variables are REFERENCES (pointers) to objects,
    not containers holding values!
    """)

    a = [1, 2, 3]
    b = a  # b points to the SAME list as a

    print("    a = [1, 2, 3]")
    print("    b = a")
    print()
    print(f"    id(a) = {id(a)}")
    print(f"    id(b) = {id(b)}")
    print(f"    a is b → {a is b}  (same object!)")

    a.append(4)
    print()
    print("    a.append(4)")
    print(f"    a = {a}")
    print(f"    b = {b}  (b also changed!)")

    print("""

    To create a copy instead:
        b = a.copy()    # Shallow copy
        b = a[:]        # Slice copy
        import copy
        b = copy.deepcopy(a)  # Deep copy
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: Reference Counting
    # =========================================================================
    print_section("2. Reference Counting")

    print("""
    Python tracks how many references point to each object.
    When the count reaches zero, the memory can be freed.

    Use sys.getrefcount() to check (note: it adds 1 for the call itself).
    """)

    x = "hello"
    print(f'    x = "hello"')
    print(f'    sys.getrefcount(x) = {sys.getrefcount(x)}')

    y = x  # Add another reference
    print(f'    y = x')
    print(f'    sys.getrefcount(x) = {sys.getrefcount(x)}')

    my_list = [x, x, x]  # Three more references
    print(f'    my_list = [x, x, x]')
    print(f'    sys.getrefcount(x) = {sys.getrefcount(x)}')

    print("""

    When references are removed:
    """)

    class TrackedObject:
        def __init__(self, name):
            self.name = name
            print(f"        Created: {name}")

        def __del__(self):
            print(f"        Deleted: {self.name}")

    print("    class TrackedObject:")
    print('        def __del__(self):')
    print('            print(f"Deleted: {self.name}")')
    print()
    print("    obj = TrackedObject('test')")
    obj = TrackedObject('test')
    print("    del obj  # Remove reference")
    del obj

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Garbage Collection
    # =========================================================================
    print_section("3. Garbage Collection")

    print("""
    Reference counting has a weakness: circular references.

    Example of circular reference:
        a = []
        b = []
        a.append(b)  # a references b
        b.append(a)  # b references a

    Even if we delete a and b, they reference each other,
    so reference count never reaches zero!

    Python's garbage collector (gc module) handles this.
    """)

    print("""
    gc module functions:

    gc.collect()       - Run garbage collection
    gc.get_count()     - Get collection counts
    gc.get_objects()   - Get all tracked objects
    gc.disable()       - Disable automatic GC
    gc.enable()        - Enable automatic GC
    """)

    # Demonstrate circular reference
    print("\n    Creating circular reference:")

    class Node:
        def __init__(self, name):
            self.name = name
            self.ref = None

    node1 = Node("A")
    node2 = Node("B")
    node1.ref = node2
    node2.ref = node1

    print("    node1 = Node('A')")
    print("    node2 = Node('B')")
    print("    node1.ref = node2  # A -> B")
    print("    node2.ref = node1  # B -> A (circular!)")

    # Delete references
    del node1
    del node2

    print("\n    del node1, del node2")
    print(f"    Objects collected: {gc.collect()}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Memory Size of Objects
    # =========================================================================
    print_section("4. Memory Size of Objects")

    print("""
    Use sys.getsizeof() to check object memory size in bytes.
    Note: This is the size of the object itself, not contents!
    """)

    objects = [
        ("int (0)", 0),
        ("int (1)", 1),
        ("int (10**100)", 10**100),
        ("float", 3.14),
        ('str ("a")', "a"),
        ('str ("hello world")', "hello world"),
        ("empty list", []),
        ("list [1,2,3]", [1, 2, 3]),
        ("empty dict", {}),
        ("dict {'a':1}", {"a": 1}),
        ("empty set", set()),
        ("tuple ()", ()),
        ("tuple (1,2,3)", (1, 2, 3)),
    ]

    print(f"    {'Object':<25} {'Size (bytes)':<15}")
    print("    " + "-" * 40)
    for name, obj in objects:
        print(f"    {name:<25} {sys.getsizeof(obj):<15}")

    print("""

    ⚠️  Important: sys.getsizeof() doesn't count:
    • Contents of containers (just the container itself)
    • Referenced objects

    For total memory including contents, use:
    """)

    def total_size(obj, seen=None):
        """Calculate total size including contents"""
        size = sys.getsizeof(obj)
        if seen is None:
            seen = set()
        obj_id = id(obj)
        if obj_id in seen:
            return 0
        seen.add(obj_id)
        if isinstance(obj, dict):
            size += sum(total_size(k, seen) + total_size(v, seen)
                       for k, v in obj.items())
        elif hasattr(obj, '__iter__') and not isinstance(obj, (str, bytes)):
            size += sum(total_size(i, seen) for i in obj)
        return size

    my_dict = {"name": "Alice", "age": 25, "data": [1, 2, 3, 4, 5]}
    print(f"    my_dict = {my_dict}")
    print(f"    sys.getsizeof(my_dict) = {sys.getsizeof(my_dict)}")
    print(f"    total_size(my_dict)    = {total_size(my_dict)}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: Common Memory Pitfalls
    # =========================================================================
    print_section("5. Common Memory Pitfalls")

    print("""
    PITFALL 1: Large string concatenation in loops

    BAD:
        result = ""
        for i in range(10000):
            result += str(i)  # Creates new string each time!

    GOOD:
        parts = []
        for i in range(10000):
            parts.append(str(i))
        result = "".join(parts)

    Or use list comprehension:
        result = "".join(str(i) for i in range(10000))
    """)

    print("""

    PITFALL 2: Holding references in closures
    """)

    print("""
    BAD:
        def create_functions():
            functions = []
            for i in range(1000):
                def func():
                    return large_data  # Keeps large_data alive!
                functions.append(func)
            return functions

    GOOD:
        def create_functions():
            functions = []
            for i in range(1000):
                def func(data=large_data):  # Copy as default arg
                    return data
                functions.append(func)
            return functions
    """)

    print("""

    PITFALL 3: Mutable default arguments
    """)

    def bad_append(item, lst=[]):
        lst.append(item)
        return lst

    def good_append(item, lst=None):
        if lst is None:
            lst = []
        lst.append(item)
        return lst

    print("""
    BAD:
        def append(item, lst=[]):  # Shared across calls!
            lst.append(item)
            return lst

        append(1)  # [1]
        append(2)  # [1, 2]  <- Unexpected!

    GOOD:
        def append(item, lst=None):
            if lst is None:
                lst = []
            lst.append(item)
            return lst
    """)

    print(f"    bad_append(1)  → {bad_append(1)}")
    print(f"    bad_append(2)  → {bad_append(2)}  (same list!)")
    print(f"    good_append(1) → {good_append(1)}")
    print(f"    good_append(2) → {good_append(2)}  (new list)")

    interactive_check(
        "Why is string += in a loop inefficient?",
        "creates new string each time",
        "Strings are immutable, so each += creates a new string"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Weak References
    # =========================================================================
    print_section("6. Weak References")

    print("""
    A weak reference doesn't prevent garbage collection.
    Useful for caches and avoiding circular reference issues.

    Use the weakref module:
    """)

    class ExpensiveObject:
        def __init__(self, name):
            self.name = name

        def __repr__(self):
            return f"ExpensiveObject({self.name})"

    obj = ExpensiveObject("important")
    weak_ref = weakref.ref(obj)

    print("""
    import weakref

    obj = ExpensiveObject("important")
    weak_ref = weakref.ref(obj)
    """)

    print(f"    weak_ref() → {weak_ref()}")
    print(f"    obj exists: {obj}")

    del obj
    gc.collect()

    print("\n    del obj")
    print(f"    weak_ref() → {weak_ref()}  (object was garbage collected)")

    print("""

    WeakValueDictionary - Values are weak references:
    """)

    print("""
    cache = weakref.WeakValueDictionary()
    obj = ExpensiveObject("cached")
    cache["key"] = obj

    print(cache["key"])  # Works
    del obj
    print(cache.get("key"))  # None - object was collected
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Slots
    # =========================================================================
    print_section("7. __slots__ - Memory-Efficient Classes")

    print("""
    By default, Python objects store attributes in a dict (__dict__).
    __slots__ replaces this with a fixed array, saving memory.

    Useful when creating many instances of a class.
    """)

    class RegularPoint:
        def __init__(self, x, y):
            self.x = x
            self.y = y

    class SlottedPoint:
        __slots__ = ['x', 'y']

        def __init__(self, x, y):
            self.x = x
            self.y = y

    print("""
    class RegularPoint:
        def __init__(self, x, y):
            self.x = x
            self.y = y

    class SlottedPoint:
        __slots__ = ['x', 'y']

        def __init__(self, x, y):
            self.x = x
            self.y = y
    """)

    regular = RegularPoint(1, 2)
    slotted = SlottedPoint(1, 2)

    print(f"    Regular point size: {sys.getsizeof(regular)} + {sys.getsizeof(regular.__dict__)} (__dict__) bytes")
    print(f"    Slotted point size: {sys.getsizeof(slotted)} bytes")

    print("""

    ⚠️  __slots__ limitations:
    • Cannot add new attributes dynamically
    • Cannot use __dict__ or __weakref__ (unless in slots)
    • Must define slots in every class in inheritance chain
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Generators for Memory Efficiency
    # =========================================================================
    print_section("8. Generators for Memory Efficiency")

    print("""
    Generators produce values on-demand instead of storing all in memory.

    BAD (stores all in memory):
        def get_squares(n):
            return [x**2 for x in range(n)]

    GOOD (generates one at a time):
        def get_squares(n):
            for x in range(n):
                yield x**2
    """)

    def list_squares(n):
        return [x**2 for x in range(n)]

    def gen_squares(n):
        for x in range(n):
            yield x**2

    n = 10000
    list_result = list_squares(n)
    gen_result = gen_squares(n)

    print(f"    n = {n}")
    print(f"    List size: {sys.getsizeof(list_result)} bytes")
    print(f"    Generator size: {sys.getsizeof(gen_result)} bytes")

    print("""

    Generator expressions (like list comprehensions):
    """)

    list_comp = [x**2 for x in range(10000)]
    gen_exp = (x**2 for x in range(10000))

    print(f"    list_comp = [x**2 for x in range(10000)]")
    print(f"    gen_exp = (x**2 for x in range(10000))")
    print(f"    List size: {sys.getsizeof(list_comp)} bytes")
    print(f"    Generator size: {sys.getsizeof(gen_exp)} bytes")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Memory Profiling
    # =========================================================================
    print_section("9. Memory Profiling Tools")

    print("""
    Tools for analyzing memory usage:

    1. tracemalloc (built-in) - Track memory allocations
    """)

    import tracemalloc

    print("""
    import tracemalloc

    tracemalloc.start()

    # Your code here
    data = [i**2 for i in range(10000)]

    current, peak = tracemalloc.get_traced_memory()
    print(f"Current: {current / 1024:.2f} KB")
    print(f"Peak: {peak / 1024:.2f} KB")

    tracemalloc.stop()
    """)

    tracemalloc.start()
    data = [i**2 for i in range(10000)]
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"    Current memory: {current / 1024:.2f} KB")
    print(f"    Peak memory: {peak / 1024:.2f} KB")

    print("""

    2. External tools (install separately):

    • memory_profiler - Line-by-line memory usage
      pip install memory_profiler

      from memory_profiler import profile

      @profile
      def my_function():
          ...

    • objgraph - Visualize object references
      pip install objgraph

      import objgraph
      objgraph.show_most_common_types()

    • pympler - Detailed memory analysis
      pip install pympler
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Best Practices
    # =========================================================================
    print_section("10. Memory Optimization Best Practices")

    print("""
    ┌────────────────────────────────────────────────────────────┐
    │              MEMORY OPTIMIZATION CHECKLIST                 │
    ├────────────────────────────────────────────────────────────┤
    │                                                            │
    │  1. USE GENERATORS for large sequences                     │
    │     • (x for x in range(n)) instead of [x for x in...]    │
    │     • yield instead of return with list                    │
    │                                                            │
    │  2. USE __slots__ for classes with many instances         │
    │     • Saves ~40-50% memory per instance                    │
    │                                                            │
    │  3. AVOID circular references or use weakref               │
    │                                                            │
    │  4. USE collections.deque for queues (not lists)          │
    │     • O(1) append/pop from both ends                       │
    │                                                            │
    │  5. CLEAR large data structures when done                  │
    │     • data.clear() or del data                             │
    │                                                            │
    │  6. USE array.array for numeric data                       │
    │     • More memory-efficient than lists                     │
    │                                                            │
    │  7. CONSIDER numpy arrays for numerical computing          │
    │     • Much more efficient than Python lists                │
    │                                                            │
    │  8. AVOID string += in loops                               │
    │     • Use ''.join() or io.StringIO                         │
    │                                                            │
    │  9. PROFILE before optimizing                              │
    │     • tracemalloc, memory_profiler                         │
    │                                                            │
    │  10. DON'T keep references longer than needed              │
    │                                                            │
    └────────────────────────────────────────────────────────────┘
    """)

    interactive_check(
        "Which is more memory efficient: list or generator?",
        "generator",
        "Generators produce values on-demand, not all at once"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. Memory Model:
       • Variables are references to objects
       • Multiple variables can reference the same object

    2. Reference Counting:
       • Objects are freed when ref count reaches 0
       • Check with sys.getrefcount()

    3. Garbage Collection:
       • Handles circular references
       • gc.collect() to manually trigger
       • gc.disable()/enable() to control

    4. Memory Tools:
       • sys.getsizeof() - object size
       • tracemalloc - track allocations
       • memory_profiler - line-by-line analysis

    5. Optimization Techniques:
       • Generators instead of lists
       • __slots__ for classes
       • weakref for caches
       • Avoid common pitfalls

    6. Common Pitfalls:
       • String concatenation in loops
       • Mutable default arguments
       • Circular references

    Next Steps:
    → Complete exercises/03_memory_exercises.py
    → Move on to Lesson 4: Generators and Iterators
    """)

    print("\n" + "=" * 60)
    print("  🎉 Congratulations! You've completed Advanced Lesson 3!")
    print("=" * 60)

if __name__ == "__main__":
    main()
