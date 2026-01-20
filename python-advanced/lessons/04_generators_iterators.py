#!/usr/bin/env python3
"""
=============================================================================
ADVANCED PYTHON - LESSON 4: Generators and Iterators
=============================================================================
Interactive lesson covering iteration protocols, generators, and related patterns.

Run this file: python 04_generators_iterators.py
=============================================================================
"""

import sys
from itertools import islice, count, cycle, chain, combinations, permutations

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
    print_section("ADVANCED LESSON 4: Generators and Iterators")

    print("""
    Welcome to Generators and Iterators!

    These are essential for memory-efficient Python programming.

    In this lesson, you'll learn:
    • Iterables vs Iterators
    • The iteration protocol
    • Creating custom iterators
    • Generator functions (yield)
    • Generator expressions
    • The itertools module
    • Practical applications

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: Iterables vs Iterators
    # =========================================================================
    print_section("1. Iterables vs Iterators")

    print("""
    ┌─────────────────┬──────────────────────────────────────────┐
    │ Iterable        │ An object you can iterate over           │
    │                 │ Has __iter__() method                    │
    │                 │ Examples: list, tuple, str, dict, set    │
    ├─────────────────┼──────────────────────────────────────────┤
    │ Iterator        │ An object that produces values           │
    │                 │ Has __iter__() and __next__() methods    │
    │                 │ Remembers position, exhausted after use  │
    └─────────────────┴──────────────────────────────────────────┘

    Key difference:
    • Iterable: Can create multiple iterators
    • Iterator: Can only iterate ONCE
    """)

    my_list = [1, 2, 3]
    my_iterator = iter(my_list)

    print("    my_list = [1, 2, 3]")
    print("    my_iterator = iter(my_list)")
    print()
    print(f"    next(my_iterator) → {next(my_iterator)}")
    print(f"    next(my_iterator) → {next(my_iterator)}")
    print(f"    next(my_iterator) → {next(my_iterator)}")
    print("    next(my_iterator) → StopIteration!")

    print("""

    What happens in a for loop:
    """)

    print("""
    for item in my_list:
        print(item)

    # Is equivalent to:
    iterator = iter(my_list)    # Get iterator
    while True:
        try:
            item = next(iterator)  # Get next item
            print(item)
        except StopIteration:
            break
    """)

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: The Iteration Protocol
    # =========================================================================
    print_section("2. The Iteration Protocol")

    print("""
    To make an object iterable, implement:
    • __iter__() - Returns an iterator
    • __next__() - Returns next value or raises StopIteration

    Example - A simple range-like iterator:
    """)

    class CountTo:
        """Iterator that counts from 0 to n-1"""
        def __init__(self, n):
            self.n = n
            self.current = 0

        def __iter__(self):
            return self

        def __next__(self):
            if self.current >= self.n:
                raise StopIteration
            value = self.current
            self.current += 1
            return value

    print("""
    class CountTo:
        def __init__(self, n):
            self.n = n
            self.current = 0

        def __iter__(self):
            return self

        def __next__(self):
            if self.current >= self.n:
                raise StopIteration
            value = self.current
            self.current += 1
            return value
    """)

    print("    for i in CountTo(5):")
    print("        print(i)")
    print()
    print("    Output:", end=" ")
    for i in CountTo(5):
        print(i, end=" ")
    print()

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Separating Iterable and Iterator
    # =========================================================================
    print_section("3. Separating Iterable and Iterator")

    print("""
    Best practice: Separate the iterable from the iterator.
    This allows multiple iterations over the same data.

    Example:
    """)

    class MyRange:
        """Iterable that creates fresh iterators"""
        def __init__(self, n):
            self.n = n

        def __iter__(self):
            return MyRangeIterator(self.n)

    class MyRangeIterator:
        """Iterator for MyRange"""
        def __init__(self, n):
            self.n = n
            self.current = 0

        def __iter__(self):
            return self

        def __next__(self):
            if self.current >= self.n:
                raise StopIteration
            value = self.current
            self.current += 1
            return value

    print("""
    class MyRange:
        def __init__(self, n):
            self.n = n

        def __iter__(self):
            return MyRangeIterator(self.n)  # Fresh iterator each time

    class MyRangeIterator:
        def __init__(self, n):
            self.n = n
            self.current = 0

        def __next__(self):
            ...
    """)

    my_range = MyRange(3)
    print("    my_range = MyRange(3)")
    print()
    print("    # First iteration:")
    print("    ", list(my_range))
    print("    # Second iteration (works!):")
    print("    ", list(my_range))

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Generator Functions
    # =========================================================================
    print_section("4. Generator Functions (yield)")

    print("""
    Generators are a simple way to create iterators.
    Use 'yield' instead of 'return'.

    When a generator function is called:
    • It returns a generator object (doesn't execute immediately)
    • Each call to next() runs until the next yield
    • The function state is saved between calls

    Example:
    """)

    def count_to(n):
        """Generator that counts from 0 to n-1"""
        i = 0
        while i < n:
            yield i
            i += 1

    print("""
    def count_to(n):
        i = 0
        while i < n:
            yield i
            i += 1
    """)

    gen = count_to(5)
    print(f"    gen = count_to(5)")
    print(f"    type(gen) → {type(gen)}")
    print()
    print(f"    next(gen) → {next(gen)}")
    print(f"    next(gen) → {next(gen)}")
    print(f"    next(gen) → {next(gen)}")
    print()
    print(f"    list(count_to(5)) → {list(count_to(5))}")

    print("""

    Comparison - Generator vs List:
    """)

    def list_squares(n):
        result = []
        for i in range(n):
            result.append(i ** 2)
        return result

    def gen_squares(n):
        for i in range(n):
            yield i ** 2

    n = 10000
    list_result = list_squares(n)
    gen_result = gen_squares(n)

    print(f"    def list_squares(n):     def gen_squares(n):")
    print(f"        result = []              for i in range(n):")
    print(f"        for i in range(n):           yield i ** 2")
    print(f"            result.append(i**2)")
    print(f"        return result")
    print()
    print(f"    Memory comparison (n={n}):")
    print(f"    list_squares: {sys.getsizeof(list_result):,} bytes")
    print(f"    gen_squares:  {sys.getsizeof(gen_result):,} bytes")

    interactive_check(
        "What keyword makes a function return a generator?",
        "yield",
        "yield pauses the function and returns a value"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: Generator Expressions
    # =========================================================================
    print_section("5. Generator Expressions")

    print("""
    Generator expressions are like list comprehensions,
    but use parentheses and produce generators.

    Syntax:
        (expression for item in iterable if condition)

    Example:
    """)

    list_comp = [x**2 for x in range(10)]
    gen_exp = (x**2 for x in range(10))

    print("    # List comprehension - creates list immediately")
    print("    list_comp = [x**2 for x in range(10)]")
    print(f"    → {list_comp}")
    print(f"    Memory: {sys.getsizeof(list_comp)} bytes")
    print()
    print("    # Generator expression - creates generator")
    print("    gen_exp = (x**2 for x in range(10))")
    print(f"    → {gen_exp}")
    print(f"    Memory: {sys.getsizeof(gen_exp)} bytes")
    print()
    print(f"    list(gen_exp) → {list((x**2 for x in range(10)))}")

    print("""

    Using generator expressions with functions:
    """)

    numbers = range(10)
    total = sum(x**2 for x in numbers)  # No extra parentheses needed
    print(f"    sum(x**2 for x in range(10)) → {total}")

    words = ["hello", "world", "python"]
    max_len = max(len(w) for w in words)
    print(f'    max(len(w) for w in ["hello", "world", "python"]) → {max_len}')

    any_even = any(x % 2 == 0 for x in [1, 3, 5, 6, 7])
    print(f"    any(x % 2 == 0 for x in [1, 3, 5, 6, 7]) → {any_even}")

    all_positive = all(x > 0 for x in [1, 2, 3, 4, 5])
    print(f"    all(x > 0 for x in [1, 2, 3, 4, 5]) → {all_positive}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: yield from
    # =========================================================================
    print_section("6. yield from")

    print("""
    'yield from' delegates to another generator.

    Without yield from:
        def chain_generators(gen1, gen2):
            for item in gen1:
                yield item
            for item in gen2:
                yield item

    With yield from:
        def chain_generators(gen1, gen2):
            yield from gen1
            yield from gen2
    """)

    def countdown(n):
        while n > 0:
            yield n
            n -= 1

    def countup(n):
        for i in range(1, n + 1):
            yield i

    def count_both(n):
        yield from countdown(n)
        yield "---"
        yield from countup(n)

    print("""
    def countdown(n):
        while n > 0:
            yield n
            n -= 1

    def countup(n):
        for i in range(1, n + 1):
            yield i

    def count_both(n):
        yield from countdown(n)
        yield "---"
        yield from countup(n)
    """)

    print(f"    list(count_both(3)) → {list(count_both(3))}")

    print("""

    Useful for recursive generators:
    """)

    def flatten(nested):
        """Flatten a nested list"""
        for item in nested:
            if isinstance(item, list):
                yield from flatten(item)  # Recursively yield
            else:
                yield item

    nested = [1, [2, 3], [4, [5, 6]], 7]
    print(f"    nested = {nested}")
    print(f"    list(flatten(nested)) → {list(flatten(nested))}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: Generator Methods
    # =========================================================================
    print_section("7. Generator Methods: send, throw, close")

    print("""
    Generators have special methods for two-way communication:

    • send(value) - Send a value INTO the generator
    • throw(exception) - Raise an exception in the generator
    • close() - Terminate the generator
    """)

    def echo():
        """Generator that echoes values sent to it"""
        print("        Generator started")
        while True:
            value = yield
            print(f"        Received: {value}")

    print("""
    def echo():
        print("Generator started")
        while True:
            value = yield
            print(f"Received: {value}")
    """)

    gen = echo()
    print("    gen = echo()")
    print("    next(gen)     # Start the generator")
    next(gen)
    print('    gen.send("Hello")')
    gen.send("Hello")
    print('    gen.send("World")')
    gen.send("World")
    print("    gen.close()   # Stop the generator")
    gen.close()

    print("""

    Example - Accumulator:
    """)

    def accumulator():
        """Generator that accumulates values"""
        total = 0
        while True:
            value = yield total
            if value is not None:
                total += value

    print("""
    def accumulator():
        total = 0
        while True:
            value = yield total
            if value is not None:
                total += value
    """)

    acc = accumulator()
    print("    acc = accumulator()")
    print(f"    next(acc)     → {next(acc)}")
    print(f"    acc.send(10)  → {acc.send(10)}")
    print(f"    acc.send(20)  → {acc.send(20)}")
    print(f"    acc.send(5)   → {acc.send(5)}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: itertools Module
    # =========================================================================
    print_section("8. The itertools Module")

    print("""
    itertools provides efficient iterator building blocks.

    Infinite iterators:
    """)

    print("    from itertools import count, cycle, repeat")
    print()
    print("    # count(start, step) - count forever")
    print("    list(islice(count(10, 2), 5))  →", list(islice(count(10, 2), 5)))
    print()
    print("    # cycle(iterable) - repeat infinitely")
    colors = ['red', 'green', 'blue']
    print(f"    colors = {colors}")
    print("    list(islice(cycle(colors), 7)) →", list(islice(cycle(colors), 7)))

    print("""

    Finite iterators:
    """)

    print("    from itertools import chain, islice, takewhile, dropwhile")
    print()
    print("    # chain - combine iterables")
    print("    list(chain([1,2], [3,4], [5,6])) →", list(chain([1,2], [3,4], [5,6])))

    print()
    print("    # islice - slice an iterator")
    print("    list(islice(range(100), 5, 10)) →", list(islice(range(100), 5, 10)))

    from itertools import takewhile, dropwhile

    nums = [1, 3, 5, 7, 2, 4, 6, 8]
    print(f"\n    nums = {nums}")
    print("    # takewhile - take while condition is True")
    print("    list(takewhile(lambda x: x < 6, nums)) →", list(takewhile(lambda x: x < 6, nums)))
    print("    # dropwhile - skip while condition is True")
    print("    list(dropwhile(lambda x: x < 6, nums)) →", list(dropwhile(lambda x: x < 6, nums)))

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: More itertools
    # =========================================================================
    print_section("9. More itertools Functions")

    print("""
    Combinatoric iterators:
    """)

    from itertools import product, permutations, combinations

    print("    from itertools import product, permutations, combinations")
    print()
    print("    # product - Cartesian product")
    print("    list(product('AB', '12')) →", list(product('AB', '12')))
    print()
    print("    # permutations - all orderings")
    print("    list(permutations('ABC', 2)) →", list(permutations('ABC', 2)))
    print()
    print("    # combinations - selections without order")
    print("    list(combinations('ABCD', 2)) →", list(combinations('ABCD', 2)))

    print("""

    Grouping and filtering:
    """)

    from itertools import groupby, filterfalse

    print("    from itertools import groupby, filterfalse")
    print()

    # groupby example
    data = [('a', 1), ('a', 2), ('b', 3), ('b', 4), ('a', 5)]
    print(f"    data = {data}")
    print("    # groupby - group consecutive elements")
    print("    for key, group in groupby(data, key=lambda x: x[0]):")
    print("        print(key, list(group))")
    print("    Output:")
    for key, group in groupby(data, key=lambda x: x[0]):
        print(f"        {key}: {list(group)}")

    print()
    print("    # filterfalse - opposite of filter")
    nums = range(10)
    print(f"    list(filterfalse(lambda x: x % 2, range(10))) →",
          list(filterfalse(lambda x: x % 2, range(10))))

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Practical Examples
    # =========================================================================
    print_section("10. Practical Examples")

    print("""
    Example 1: Reading large files line by line
    """)

    print("""
    def read_large_file(filename):
        '''Generator to read file line by line'''
        with open(filename, 'r') as f:
            for line in f:
                yield line.strip()

    # Process file without loading entire file into memory
    for line in read_large_file('huge_file.txt'):
        process(line)
    """)

    print("""

    Example 2: Pagination
    """)

    def paginate(items, page_size):
        """Generator for paginated results"""
        page = []
        for item in items:
            page.append(item)
            if len(page) == page_size:
                yield page
                page = []
        if page:
            yield page

    items = range(1, 11)
    print("    def paginate(items, page_size):")
    print("        page = []")
    print("        for item in items:")
    print("            page.append(item)")
    print("            if len(page) == page_size:")
    print("                yield page")
    print("                page = []")
    print("        if page:")
    print("            yield page")
    print()
    print(f"    list(paginate(range(1, 11), 3)) →")
    for page in paginate(items, 3):
        print(f"        {page}")

    print("""

    Example 3: Sliding window
    """)

    def sliding_window(iterable, size):
        """Generator for sliding window over sequence"""
        from collections import deque
        window = deque(maxlen=size)
        for item in iterable:
            window.append(item)
            if len(window) == size:
                yield tuple(window)

    data = [1, 2, 3, 4, 5, 6]
    print(f"    data = {data}")
    print(f"    list(sliding_window(data, 3)) → {list(sliding_window(data, 3))}")

    interactive_check(
        "What's the main advantage of generators for large datasets?",
        "memory efficiency",
        "Generators produce values on-demand, not all at once"
    )

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. Iterables vs Iterators:
       • Iterable: has __iter__(), can create multiple iterators
       • Iterator: has __iter__() and __next__(), one-time use

    2. Custom Iterators:
       • Implement __iter__() and __next__()
       • Raise StopIteration when exhausted

    3. Generator Functions:
       • Use 'yield' to produce values lazily
       • State is preserved between calls
       • Memory efficient for large sequences

    4. Generator Expressions:
       • (expr for x in iterable if cond)
       • Like list comprehensions but lazy

    5. yield from:
       • Delegate to another generator
       • Useful for recursive generators

    6. itertools:
       • count, cycle, repeat - infinite
       • chain, islice, takewhile - finite
       • product, permutations, combinations - combinatoric

    7. When to Use Generators:
       • Processing large files
       • Streaming data
       • Infinite sequences
       • Pipeline processing

    Next Steps:
    → Complete exercises/04_generators_exercises.py
    → Move on to Command Line module
    """)

    print("\n" + "=" * 60)
    print("  🎉 Congratulations! You've completed Advanced Lesson 4!")
    print("=" * 60)

if __name__ == "__main__":
    main()
