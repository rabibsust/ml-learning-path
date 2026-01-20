#!/usr/bin/env python3
"""
=============================================================================
ADVANCED PYTHON - LESSON 1: Classes and Object-Oriented Programming
=============================================================================
Interactive lesson covering OOP concepts, classes, inheritance, and more.

Run this file: python 01_classes_and_oop.py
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
    print_section("ADVANCED LESSON 1: Classes and OOP")

    print("""
    Welcome to Advanced Python!

    Object-Oriented Programming (OOP) is a paradigm that organizes
    code around objects - instances of classes.

    In this lesson, you'll learn:
    • Classes and objects
    • __init__ and self
    • Instance vs class attributes
    • Methods (instance, class, static)
    • Inheritance and polymorphism
    • Magic methods (dunder methods)
    • Properties and encapsulation
    • Dataclasses

    Press Enter to start...
    """)
    input()

    # =========================================================================
    # SECTION 1: What is a Class?
    # =========================================================================
    print_section("1. What is a Class?")

    print("""
    A class is a blueprint for creating objects.
    An object is an instance of a class.

    Analogy:
    • Class = Blueprint of a house
    • Object = Actual house built from the blueprint

    Syntax:
        class ClassName:
            # class body
            pass

    Example:
    """)

    print("""
    class Dog:
        '''A simple Dog class'''
        pass

    # Create instances (objects)
    my_dog = Dog()
    your_dog = Dog()
    """)

    class Dog:
        '''A simple Dog class'''
        pass

    my_dog = Dog()
    your_dog = Dog()

    print(f"    my_dog = Dog()   → {my_dog}")
    print(f"    type(my_dog)     → {type(my_dog)}")
    print(f"    my_dog is your_dog → {my_dog is your_dog}  (different objects)")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 2: __init__ and self
    # =========================================================================
    print_section("2. The __init__ Method and self")

    print("""
    __init__ is the constructor - called when creating an object.
    'self' refers to the instance being created/used.

    Example:
    """)

    print("""
    class Dog:
        def __init__(self, name, age):
            self.name = name    # Instance attribute
            self.age = age      # Instance attribute

    buddy = Dog("Buddy", 3)
    print(buddy.name)   # "Buddy"
    print(buddy.age)    # 3
    """)

    class Dog:
        def __init__(self, name, age):
            self.name = name
            self.age = age

    buddy = Dog("Buddy", 3)
    max_dog = Dog("Max", 5)

    print(f'    buddy = Dog("Buddy", 3)')
    print(f'    buddy.name = "{buddy.name}"')
    print(f'    buddy.age = {buddy.age}')
    print(f'\n    max_dog = Dog("Max", 5)')
    print(f'    max_dog.name = "{max_dog.name}"')

    print("""

    Why 'self'?
    • 'self' is a reference to the current instance
    • Allows each object to have its own data
    • Must be the first parameter of instance methods
    • Python passes it automatically when you call methods
    """)

    interactive_check("What is the purpose of __init__?", "constructor",
                     "It initializes (constructs) new objects")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 3: Instance Methods
    # =========================================================================
    print_section("3. Instance Methods")

    print("""
    Instance methods operate on object instances.
    They take 'self' as the first parameter.

    Example:
    """)

    print("""
    class Dog:
        def __init__(self, name, age):
            self.name = name
            self.age = age

        def bark(self):
            return f"{self.name} says Woof!"

        def birthday(self):
            self.age += 1
            return f"{self.name} is now {self.age}!"
    """)

    class Dog:
        def __init__(self, name, age):
            self.name = name
            self.age = age

        def bark(self):
            return f"{self.name} says Woof!"

        def birthday(self):
            self.age += 1
            return f"{self.name} is now {self.age}!"

    buddy = Dog("Buddy", 3)
    print(f'    buddy = Dog("Buddy", 3)')
    print(f'    buddy.bark()     → "{buddy.bark()}"')
    print(f'    buddy.birthday() → "{buddy.birthday()}"')
    print(f'    buddy.age        → {buddy.age}')

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 4: Class vs Instance Attributes
    # =========================================================================
    print_section("4. Class vs Instance Attributes")

    print("""
    Instance attributes: Unique to each object (defined in __init__)
    Class attributes: Shared by all instances (defined in class body)

    Example:
    """)

    print("""
    class Dog:
        species = "Canis familiaris"  # Class attribute

        def __init__(self, name):
            self.name = name          # Instance attribute
    """)

    class Dog:
        species = "Canis familiaris"  # Class attribute
        count = 0

        def __init__(self, name):
            self.name = name          # Instance attribute
            Dog.count += 1            # Modify class attribute

    buddy = Dog("Buddy")
    max_dog = Dog("Max")

    print(f'    buddy = Dog("Buddy")')
    print(f'    max_dog = Dog("Max")')
    print(f'')
    print(f'    # Class attribute (same for all)')
    print(f'    buddy.species  → "{buddy.species}"')
    print(f'    max_dog.species → "{max_dog.species}"')
    print(f'    Dog.species    → "{Dog.species}"')
    print(f'')
    print(f'    # Instance attribute (unique)')
    print(f'    buddy.name  → "{buddy.name}"')
    print(f'    max_dog.name → "{max_dog.name}"')
    print(f'')
    print(f'    # Class attribute tracking')
    print(f'    Dog.count → {Dog.count} (total dogs created)')

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 5: Class Methods and Static Methods
    # =========================================================================
    print_section("5. Class Methods and Static Methods")

    print("""
    Three types of methods:
    • Instance methods: Use self, operate on instances
    • Class methods: Use cls, operate on the class
    • Static methods: Neither, utility functions

    Syntax:
    """)

    print("""
    class MyClass:
        class_attr = 0

        @classmethod
        def class_method(cls):
            # Access class through 'cls'
            return cls.class_attr

        @staticmethod
        def static_method(x, y):
            # No access to class or instance
            return x + y
    """)

    class Circle:
        pi = 3.14159

        def __init__(self, radius):
            self.radius = radius

        def area(self):
            """Instance method - uses self"""
            return Circle.pi * self.radius ** 2

        @classmethod
        def from_diameter(cls, diameter):
            """Class method - alternative constructor"""
            return cls(diameter / 2)

        @staticmethod
        def is_valid_radius(value):
            """Static method - utility function"""
            return value > 0

    print("    class Circle:")
    print("        @classmethod")
    print("        def from_diameter(cls, diameter):")
    print("            return cls(diameter / 2)")
    print("")
    print("        @staticmethod")
    print("        def is_valid_radius(value):")
    print("            return value > 0")

    c1 = Circle(5)
    c2 = Circle.from_diameter(10)  # Class method as factory

    print(f"\n    c1 = Circle(5)")
    print(f"    c2 = Circle.from_diameter(10)  # Creates Circle(5)")
    print(f"    c1.radius → {c1.radius}")
    print(f"    c2.radius → {c2.radius}")
    print(f"    Circle.is_valid_radius(-1) → {Circle.is_valid_radius(-1)}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 6: Inheritance
    # =========================================================================
    print_section("6. Inheritance")

    print("""
    Inheritance allows a class to inherit from another class.

    • Parent/Base/Super class: The class being inherited from
    • Child/Derived/Sub class: The class that inherits

    Syntax:
        class Child(Parent):
            pass

    Example:
    """)

    print("""
    class Animal:
        def __init__(self, name):
            self.name = name

        def speak(self):
            return "Some sound"

    class Dog(Animal):
        def speak(self):
            return f"{self.name} says Woof!"

    class Cat(Animal):
        def speak(self):
            return f"{self.name} says Meow!"
    """)

    class Animal:
        def __init__(self, name):
            self.name = name

        def speak(self):
            return "Some sound"

        def info(self):
            return f"I am {self.name}"

    class Dog(Animal):
        def speak(self):
            return f"{self.name} says Woof!"

    class Cat(Animal):
        def speak(self):
            return f"{self.name} says Meow!"

    dog = Dog("Buddy")
    cat = Cat("Whiskers")

    print(f'    dog = Dog("Buddy")')
    print(f'    cat = Cat("Whiskers")')
    print(f'')
    print(f'    dog.speak() → "{dog.speak()}"')
    print(f'    cat.speak() → "{cat.speak()}"')
    print(f'    dog.info()  → "{dog.info()}"  (inherited method)')

    interactive_check("What is it called when a child class redefines a parent method?", "overriding",
                     "Method overriding replaces the parent's implementation")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 7: super()
    # =========================================================================
    print_section("7. The super() Function")

    print("""
    super() calls methods from the parent class.
    Essential when extending (not replacing) parent behavior.

    Example:
    """)

    print("""
    class Animal:
        def __init__(self, name):
            self.name = name

    class Dog(Animal):
        def __init__(self, name, breed):
            super().__init__(name)  # Call parent's __init__
            self.breed = breed      # Add new attribute
    """)

    class Animal:
        def __init__(self, name):
            self.name = name

    class Dog(Animal):
        def __init__(self, name, breed):
            super().__init__(name)  # Call parent's __init__
            self.breed = breed      # Add new attribute

        def info(self):
            return f"{self.name} is a {self.breed}"

    buddy = Dog("Buddy", "Golden Retriever")
    print(f'    buddy = Dog("Buddy", "Golden Retriever")')
    print(f'    buddy.name  → "{buddy.name}"  (from Animal)')
    print(f'    buddy.breed → "{buddy.breed}"  (from Dog)')
    print(f'    buddy.info() → "{buddy.info()}"')

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 8: Multiple Inheritance
    # =========================================================================
    print_section("8. Multiple Inheritance")

    print("""
    Python supports inheriting from multiple classes.

    Syntax:
        class Child(Parent1, Parent2):
            pass

    Method Resolution Order (MRO) determines which method is called.
    """)

    print("""
    class Flyer:
        def move(self):
            return "Flying"

    class Swimmer:
        def move(self):
            return "Swimming"

    class Duck(Flyer, Swimmer):
        pass  # Inherits from both

    duck = Duck()
    print(duck.move())  # "Flying" (Flyer comes first)
    """)

    class Flyer:
        def move(self):
            return "Flying"

    class Swimmer:
        def move(self):
            return "Swimming"

    class Duck(Flyer, Swimmer):
        pass

    duck = Duck()
    print(f"    duck.move() → \"{duck.move()}\"  (from Flyer, first parent)")
    print(f"\n    Method Resolution Order (MRO):")
    print(f"    Duck.__mro__ → {[c.__name__ for c in Duck.__mro__]}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 9: Magic Methods (Dunder Methods)
    # =========================================================================
    print_section("9. Magic Methods (Dunder Methods)")

    print("""
    Magic methods have double underscores: __method__
    They enable built-in behavior for custom classes.

    Common magic methods:
    """)

    print("""
    ┌─────────────────┬────────────────────────────────────────┐
    │ Method          │ Purpose                                │
    ├─────────────────┼────────────────────────────────────────┤
    │ __init__        │ Constructor                            │
    │ __str__         │ str() representation (for users)       │
    │ __repr__        │ repr() representation (for debugging)  │
    │ __len__         │ len() function                         │
    │ __getitem__     │ Indexing: obj[key]                     │
    │ __setitem__     │ Assignment: obj[key] = value           │
    │ __eq__          │ Equality: ==                           │
    │ __lt__          │ Less than: <                           │
    │ __add__         │ Addition: +                            │
    │ __iter__        │ Iteration                              │
    │ __call__        │ Make object callable: obj()            │
    └─────────────────┴────────────────────────────────────────┘
    """)

    print("""
    Example - Custom Vector class:
    """)

    class Vector:
        def __init__(self, x, y):
            self.x = x
            self.y = y

        def __str__(self):
            return f"Vector({self.x}, {self.y})"

        def __repr__(self):
            return f"Vector({self.x}, {self.y})"

        def __add__(self, other):
            return Vector(self.x + other.x, self.y + other.y)

        def __eq__(self, other):
            return self.x == other.x and self.y == other.y

        def __len__(self):
            return 2  # 2D vector

    v1 = Vector(1, 2)
    v2 = Vector(3, 4)
    v3 = v1 + v2

    print(f"    v1 = Vector(1, 2)")
    print(f"    v2 = Vector(3, 4)")
    print(f"    str(v1)     → \"{str(v1)}\"")
    print(f"    v1 + v2     → {v1 + v2}")
    print(f"    v1 == v2    → {v1 == v2}")
    print(f"    len(v1)     → {len(v1)}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 10: Properties
    # =========================================================================
    print_section("10. Properties (Getters and Setters)")

    print("""
    Properties provide controlled access to attributes.
    Use @property decorator for getters, @attr.setter for setters.

    Example:
    """)

    print("""
    class Circle:
        def __init__(self, radius):
            self._radius = radius  # "Private" attribute

        @property
        def radius(self):
            '''Getter'''
            return self._radius

        @radius.setter
        def radius(self, value):
            '''Setter with validation'''
            if value < 0:
                raise ValueError("Radius cannot be negative")
            self._radius = value

        @property
        def area(self):
            '''Read-only computed property'''
            return 3.14159 * self._radius ** 2
    """)

    class Circle:
        def __init__(self, radius):
            self._radius = radius

        @property
        def radius(self):
            return self._radius

        @radius.setter
        def radius(self, value):
            if value < 0:
                raise ValueError("Radius cannot be negative")
            self._radius = value

        @property
        def area(self):
            return 3.14159 * self._radius ** 2

    c = Circle(5)
    print(f"    c = Circle(5)")
    print(f"    c.radius → {c.radius}  (uses getter)")
    print(f"    c.area   → {c.area:.2f}  (computed property)")

    c.radius = 10  # Uses setter
    print(f"    c.radius = 10  (uses setter)")
    print(f"    c.radius → {c.radius}")
    print(f"    c.area   → {c.area:.2f}")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 11: Encapsulation
    # =========================================================================
    print_section("11. Encapsulation (Private Attributes)")

    print("""
    Python uses naming conventions for access control:

    ┌─────────────────┬────────────────────────────────────────┐
    │ Convention      │ Meaning                                │
    ├─────────────────┼────────────────────────────────────────┤
    │ name            │ Public - accessible anywhere           │
    │ _name           │ Protected - internal use (convention)  │
    │ __name          │ Private - name mangling applied        │
    └─────────────────┴────────────────────────────────────────┘

    Note: These are conventions, not strict enforcement!
    """)

    class BankAccount:
        def __init__(self, owner, balance):
            self.owner = owner        # Public
            self._balance = balance   # Protected (convention)
            self.__pin = "1234"       # Private (name mangled)

        def get_balance(self):
            return self._balance

    account = BankAccount("Alice", 1000)
    print(f'    account = BankAccount("Alice", 1000)')
    print(f'    account.owner    → "{account.owner}"  (public)')
    print(f'    account._balance → {account._balance}  (protected, accessible)')
    print(f'    account.__pin    → AttributeError!  (name mangled)')
    print(f'    account._BankAccount__pin → "{account._BankAccount__pin}"  (can access, but shouldn\'t)')

    input("\nPress Enter to continue...")

    # =========================================================================
    # SECTION 12: Dataclasses
    # =========================================================================
    print_section("12. Dataclasses (Python 3.7+)")

    print("""
    Dataclasses reduce boilerplate for classes that mainly store data.
    Auto-generates __init__, __repr__, __eq__, and more!

    Syntax:
        from dataclasses import dataclass

        @dataclass
        class MyClass:
            field1: type
            field2: type = default
    """)

    from dataclasses import dataclass, field

    @dataclass
    class Point:
        x: float
        y: float

    @dataclass
    class Person:
        name: str
        age: int
        email: str = "unknown"

    print("""
    @dataclass
    class Person:
        name: str
        age: int
        email: str = "unknown"
    """)

    p1 = Person("Alice", 25)
    p2 = Person("Alice", 25)
    p3 = Person("Bob", 30, "bob@example.com")

    print(f'    p1 = Person("Alice", 25)')
    print(f'    p2 = Person("Alice", 25)')
    print(f'    p3 = Person("Bob", 30, "bob@example.com")')
    print(f'')
    print(f'    str(p1) → {p1}')
    print(f'    p1 == p2 → {p1 == p2}  (auto __eq__)')
    print(f'    p3.email → "{p3.email}"')

    interactive_check("What decorator creates a dataclass?", "@dataclass")

    input("\nPress Enter to continue...")

    # =========================================================================
    # SUMMARY
    # =========================================================================
    print_section("LESSON SUMMARY")

    print("""
    Key Takeaways:

    1. Classes & Objects:
       • Class = blueprint, Object = instance
       • __init__ is the constructor
       • 'self' refers to the current instance

    2. Attributes & Methods:
       • Instance attributes: unique per object
       • Class attributes: shared by all
       • @classmethod, @staticmethod decorators

    3. Inheritance:
       • class Child(Parent): ...
       • super() calls parent methods
       • Method overriding replaces parent behavior

    4. Magic Methods:
       • __str__, __repr__, __eq__, __add__, etc.
       • Enable Pythonic behavior

    5. Properties:
       • @property for getters
       • @attr.setter for setters
       • Control attribute access

    6. Dataclasses:
       • Reduce boilerplate
       • Auto-generate common methods

    Next Steps:
    → Complete exercises/01_oop_exercises.py
    → Move on to Lesson 2: Decorators
    """)

    print("\n" + "=" * 60)
    print("  🎉 Congratulations! You've completed Advanced Lesson 1!")
    print("=" * 60)

if __name__ == "__main__":
    main()
