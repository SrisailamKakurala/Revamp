"""
COMPLETE PYTHON INTERVIEW PREPARATION GUIDE
============================================
Everything you need to ace technical interviews
"""

# ============================================
# 1. BASIC SYNTAX & DATA TYPES
# ============================================

# Variables - dynamic typing, no declaration needed
name = "John"  # str
age = 25  # int
height = 5.9  # float
is_student = True  # bool
nothing = None  # NoneType

# Multiple assignment
x, y, z = 1, 2, 3
a = b = c = 0

# Type checking and conversion
print(type(age))  # <class 'int'>
num_str = str(123)  # "123"
num_int = int("456")  # 456
num_float = float("3.14")  # 3.14

# ============================================
# 2. STRINGS - CRITICAL FOR INTERVIEWS
# ============================================

s = "Hello World"

# String methods (super common in interviews)
s.lower()  # "hello world"
s.upper()  # "HELLO WORLD"
s.strip()  # removes whitespace
s.replace("World", "Python")  # "Hello Python"
s.split()  # ["Hello", "World"]
s.startswith("Hello")  # True
s.endswith("World")  # True
s.find("World")  # 6 (index, returns -1 if not found)
s.index("World")  # 6 (raises ValueError if not found)

# String slicing - MASTER THIS
text = "Python"
text[0]  # "P" - first char
text[-1]  # "n" - last char
text[0:3]  # "Pyt" - slice [start:end] (end not included)
text[2:]  # "thon" - from index 2 to end
text[:3]  # "Pyt" - from start to index 3
text[::2]  # "Pto" - every 2nd char
text[::-1]  # "nohtyP" - REVERSE STRING (interview favorite!)

# String formatting - 3 ways
name, age = "Alice", 30
# 1. f-strings (modern, preferred)
msg1 = f"My name is {name} and I'm {age}"
# 2. format method
msg2 = "My name is {} and I'm {}".format(name, age)
# 3. % formatting (old style)
msg3 = "My name is %s and I'm %d" % (name, age)

# String immutability - strings cannot be changed
s = "hello"
# s[0] = "H"  # TypeError! Can't modify
s = "H" + s[1:]  # Create new string instead

# Common string operations
"".join(["a", "b", "c"])  # "abc" - join list to string
list("abc")  # ["a", "b", "c"] - string to list
ord("A")  # 65 - char to ASCII
chr(65)  # "A" - ASCII to char

# ============================================
# 3. LISTS - MOST IMPORTANT DATA STRUCTURE
# ============================================

# Creating lists
nums = [1, 2, 3, 4, 5]
mixed = [1, "two", 3.0, True]
empty = []
nested = [[1, 2], [3, 4]]

# List methods - KNOW THESE COLD
nums.append(6)  # Add to end: [1,2,3,4,5,6]
nums.insert(0, 0)  # Insert at index: [0,1,2,3,4,5,6]
nums.extend([7, 8])  # Add multiple: [0,1,2,3,4,5,6,7,8]
nums.pop()  # Remove & return last: 8
nums.pop(0)  # Remove & return at index: 0
nums.remove(3)  # Remove first occurrence of value
nums.reverse()  # Reverse in-place
nums.sort()  # Sort in-place
nums.sort(reverse=True)  # Sort descending
len(nums)  # Length
nums.count(2)  # Count occurrences
nums.index(5)  # Find index of value
nums.clear()  # Remove all elements

# List slicing - same as strings
arr = [0, 1, 2, 3, 4, 5]
arr[1:4]  # [1, 2, 3]
arr[::2]  # [0, 2, 4] - every 2nd element
arr[::-1]  # [5, 4, 3, 2, 1, 0] - reverse

# List comprehension - POWERFUL & COMMON
squares = [x**2 for x in range(10)]  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]
matrix = [[i*j for j in range(3)] for i in range(3)]  # nested

# List unpacking
first, *rest = [1, 2, 3, 4]  # first=1, rest=[2,3,4]
first, *middle, last = [1, 2, 3, 4, 5]  # first=1, middle=[2,3,4], last=5

# Copying lists (INTERVIEW TRAP!)
original = [1, 2, 3]
shallow = original  # Same reference! Changes affect both
copy1 = original[:]  # Shallow copy - works for 1D
copy2 = original.copy()  # Shallow copy
import copy
deep = copy.deepcopy(original)  # Deep copy for nested lists

# List operations
[1, 2] + [3, 4]  # [1, 2, 3, 4] - concatenation
[1, 2] * 3  # [1, 2, 1, 2, 1, 2] - repetition
2 in [1, 2, 3]  # True - membership

# ============================================
# 4. TUPLES - IMMUTABLE LISTS
# ============================================

t = (1, 2, 3)
single = (1,)  # Note the comma for single element
t[0]  # 1 - indexing works
# t[0] = 5  # TypeError - immutable!

# Tuple packing/unpacking
coords = 10, 20  # packing
x, y = coords  # unpacking
a, b = b, a  # swap without temp variable

# Why use tuples? Faster, hashable (can be dict keys), immutable

# ============================================
# 5. SETS - UNIQUE ELEMENTS, NO ORDER
# ============================================

s = {1, 2, 3, 4, 5}
s2 = set([1, 2, 2, 3, 3])  # {1, 2, 3} - duplicates removed

# Set operations - GREAT for interviews
s.add(6)  # Add element
s.remove(1)  # Remove (raises KeyError if not found)
s.discard(1)  # Remove (no error if not found)
s.pop()  # Remove and return arbitrary element

# Set mathematics
a = {1, 2, 3}
b = {3, 4, 5}
a | b  # {1, 2, 3, 4, 5} - union
a & b  # {3} - intersection
a - b  # {1, 2} - difference
a ^ b  # {1, 2, 4, 5} - symmetric difference
a.issubset(b)  # False
a.issuperset(b)  # False

# Set comprehension
{x**2 for x in range(5)}  # {0, 1, 4, 9, 16}

# ============================================
# 6. DICTIONARIES - KEY-VALUE PAIRS
# ============================================

# Creating dictionaries
person = {"name": "Alice", "age": 30, "city": "NYC"}
person2 = dict(name="Bob", age=25)
empty = {}

# Accessing & modifying
person["name"]  # "Alice"
person.get("name")  # "Alice"
person.get("phone", "N/A")  # "N/A" - default if key missing
person["age"] = 31  # Update
person["phone"] = "123-456"  # Add new key

# Dictionary methods - CRITICAL
person.keys()  # dict_keys(['name', 'age', 'city'])
person.values()  # dict_values(['Alice', 31, 'NYC'])
person.items()  # dict_items([('name', 'Alice'), ...])
person.pop("city")  # Remove and return value
person.popitem()  # Remove and return last (key, value) pair
person.update({"email": "alice@email.com"})  # Update/add multiple
person.setdefault("age", 25)  # Set if key doesn't exist

# Dictionary comprehension
{x: x**2 for x in range(5)}  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Iterating dictionaries
for key in person:
    print(key, person[key])

for key, value in person.items():
    print(key, value)

# defaultdict - auto-initialize missing keys
from collections import defaultdict
dd = defaultdict(int)  # default value is 0
dd["count"] += 1  # Works without initialization

dd_list = defaultdict(list)
dd_list["items"].append(1)  # Works without initialization

# Counter - count occurrences
from collections import Counter
counts = Counter([1, 2, 2, 3, 3, 3])  # Counter({3: 3, 2: 2, 1: 1})
counts.most_common(2)  # [(3, 3), (2, 2)] - top 2

# OrderedDict - maintains insertion order (Python 3.7+ dicts do this too)
from collections import OrderedDict
od = OrderedDict()
od["a"] = 1
od["b"] = 2

# ============================================
# 7. CONTROL FLOW
# ============================================

# If-elif-else
x = 10
if x > 0:
    print("Positive")
elif x < 0:
    print("Negative")
else:
    print("Zero")

# Ternary operator
result = "Even" if x % 2 == 0 else "Odd"

# For loops
for i in range(5):  # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 10, 2):  # 1, 3, 5, 7, 9 (start, stop, step)
    print(i)

# Enumerate - get index and value
for idx, val in enumerate(["a", "b", "c"]):
    print(idx, val)  # 0 a, 1 b, 2 c

# Zip - iterate multiple iterables
names = ["Alice", "Bob"]
ages = [25, 30]
for name, age in zip(names, ages):
    print(name, age)

# While loops
count = 0
while count < 5:
    print(count)
    count += 1

# Break, continue, pass
for i in range(10):
    if i == 3:
        continue  # Skip this iteration
    if i == 7:
        break  # Exit loop
    if i == 5:
        pass  # Do nothing (placeholder)
    print(i)

# ============================================
# 8. FUNCTIONS - CRUCIAL FOR INTERVIEWS
# ============================================

# Basic function
def greet(name):
    return f"Hello, {name}!"

# Default arguments
def power(base, exp=2):
    return base ** exp

power(3)  # 9 (uses default exp=2)
power(3, 3)  # 27

# *args - variable positional arguments
def sum_all(*args):
    return sum(args)

sum_all(1, 2, 3, 4)  # 10

# **kwargs - variable keyword arguments
def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=30)

# Combining all
def complex_func(a, b, *args, default=10, **kwargs):
    pass

# Lambda functions - anonymous, one-line functions
square = lambda x: x**2
add = lambda x, y: x + y

# Common with map, filter, sorted
nums = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, nums))  # [1, 4, 9, 16, 25]
evens = list(filter(lambda x: x % 2 == 0, nums))  # [2, 4]
sorted_pairs = sorted([(1, 5), (3, 2), (2, 8)], key=lambda x: x[1])

# Closures - function returning function
def outer(x):
    def inner(y):
        return x + y
    return inner

add_5 = outer(5)
add_5(3)  # 8

# Decorators - ADVANCED but asked in senior interviews
def timer_decorator(func):
    import time
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Took {end - start} seconds")
        return result
    return wrapper

@timer_decorator
def slow_function():
    import time
    time.sleep(1)

# ============================================
# 9. LIST/DICT/SET COMPREHENSIONS - OPTIMIZE!
# ============================================

# List comprehension with condition
[x for x in range(20) if x % 2 == 0]  # evens

# Nested comprehension
matrix = [[1, 2, 3], [4, 5, 6]]
flat = [num for row in matrix for num in row]  # [1,2,3,4,5,6]

# Dict comprehension
{i: i**2 for i in range(5)}

# Set comprehension
{x % 3 for x in range(10)}  # {0, 1, 2}

# Generator expression (memory efficient)
gen = (x**2 for x in range(1000000))  # Doesn't create list in memory
next(gen)  # 0
next(gen)  # 1

# ============================================
# 10. ITERATORS & GENERATORS - MEMORY EFFICIENT
# ============================================

# Generator function - uses yield
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for num in countdown(5):
    print(num)  # 5, 4, 3, 2, 1

# Generator expression
gen = (x**2 for x in range(5))
list(gen)  # [0, 1, 4, 9, 16]

# itertools - powerful iteration tools
from itertools import (
    count, cycle, repeat,  # Infinite iterators
    accumulate, chain, compress, dropwhile, filterfalse, groupby,
    islice, starmap, takewhile, tee, zip_longest,
    product, permutations, combinations, combinations_with_replacement
)

# Common patterns
list(permutations([1, 2, 3]))  # All permutations
list(combinations([1, 2, 3], 2))  # All 2-element combinations
list(product([1, 2], ['a', 'b']))  # Cartesian product

# ============================================
# 11. ERROR HANDLING - PRODUCTION READY
# ============================================

# Try-except-else-finally
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error: {e}")
except Exception as e:  # Catch all exceptions
    print(f"Unexpected error: {e}")
else:
    print("No errors occurred")  # Runs if no exception
finally:
    print("Always runs")  # Cleanup code

# Common exceptions
# ValueError, TypeError, KeyError, IndexError, AttributeError
# FileNotFoundError, ImportError, ZeroDivisionError

# Raising exceptions
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age

# Custom exceptions
class CustomError(Exception):
    pass

# ============================================
# 12. FILE HANDLING - COMMON IN REAL WORK
# ============================================

# Reading files
with open("file.txt", "r") as f:
    content = f.read()  # Read entire file
    
with open("file.txt", "r") as f:
    lines = f.readlines()  # List of lines
    
with open("file.txt", "r") as f:
    for line in f:  # Memory efficient for large files
        print(line.strip())

# Writing files
with open("output.txt", "w") as f:
    f.write("Hello World\n")
    
with open("output.txt", "a") as f:  # Append mode
    f.write("New line\n")

# CSV files
import csv
with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

with open("data.csv", "w") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Age"])
    writer.writerow(["Alice", 30])

# JSON files
import json
data = {"name": "Alice", "age": 30}
with open("data.json", "w") as f:
    json.dump(data, f)

with open("data.json", "r") as f:
    loaded = json.load(f)

# ============================================
# 13. OBJECT-ORIENTED PROGRAMMING
# ============================================

# Basic class
class Person:
    # Class variable (shared by all instances)
    species = "Human"
    
    # Constructor
    def __init__(self, name, age):
        self.name = name  # Instance variable
        self.age = age
    
    # Instance method
    def greet(self):
        return f"Hi, I'm {self.name}"
    
    # String representation
    def __repr__(self):
        return f"Person(name={self.name}, age={self.age})"
    
    # Class method
    @classmethod
    def from_birth_year(cls, name, birth_year):
        return cls(name, 2024 - birth_year)
    
    # Static method
    @staticmethod
    def is_adult(age):
        return age >= 18

# Inheritance
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)  # Call parent constructor
        self.student_id = student_id
    
    def greet(self):  # Method overriding
        return f"Hi, I'm {self.name}, student #{self.student_id}"

# Multiple inheritance
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

# Property decorators - getters/setters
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

# Magic methods (dunder methods)
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):  # +
        return Vector(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):  # -
        return Vector(self.x - other.x, self.y - other.y)
    
    def __eq__(self, other):  # ==
        return self.x == other.x and self.y == other.y
    
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __len__(self):
        return 2
    
    def __getitem__(self, key):  # v[0], v[1]
        if key == 0:
            return self.x
        elif key == 1:
            return self.y
        raise IndexError

# ============================================
# 14. COMMON ALGORITHMS - INTERVIEW STAPLES
# ============================================

# Binary Search - O(log n)
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

# Two Pointers - common pattern
def two_sum_sorted(arr, target):
    left, right = 0, len(arr) - 1
    while left < right:
        current = arr[left] + arr[right]
        if current == target:
            return [left, right]
        elif current < target:
            left += 1
        else:
            right -= 1
    return []

# Sliding Window - substring problems
def max_sum_subarray(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        max_sum = max(max_sum, window_sum)
    return max_sum

# Fast & Slow Pointers (Floyd's Cycle Detection)
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

# Recursion with memoization
def fibonacci(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci(n-1, memo) + fibonacci(n-2, memo)
    return memo[n]

# Dynamic Programming - bottom-up
def fib_dp(n):
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

# Backtracking - permutations
def permute(nums):
    result = []
    def backtrack(path, remaining):
        if not remaining:
            result.append(path[:])
            return
        for i in range(len(remaining)):
            backtrack(path + [remaining[i]], remaining[:i] + remaining[i+1:])
    backtrack([], nums)
    return result

# BFS - level-order traversal
from collections import deque
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    while queue:
        node = queue.popleft()
        print(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# DFS - recursive
def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    print(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

# ============================================
# 15. DATA STRUCTURES - BUILD FROM SCRATCH
# ============================================

# Stack - LIFO
class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
    
    def pop(self):
        return self.items.pop() if self.items else None
    
    def peek(self):
        return self.items[-1] if self.items else None
    
    def is_empty(self):
        return len(self.items) == 0

# Queue - FIFO
class Queue:
    def __init__(self):
        self.items = deque()
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        return self.items.popleft() if self.items else None
    
    def is_empty(self):
        return len(self.items) == 0

# Linked List Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Binary Tree Node
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Graph - adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C']
}

# Trie (Prefix Tree)
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
    
    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end

# Heap (using heapq)
import heapq
heap = []
heapq.heappush(heap, 3)
heapq.heappush(heap, 1)
heapq.heappush(heap, 4)
smallest = heapq.heappop(heap)  # 1

# Min heap by default, for max heap negate values
max_heap = []
heapq.heappush(max_heap, -3)
heapq.heappush(max_heap, -1)
largest = -heapq.heappop(max_heap)  # 3

# ============================================
# 16. IMPORTANT BUILT-IN FUNCTIONS
# ============================================

# Math operations
abs(-5)  # 5
pow(2, 3)  # 8
min(1, 2, 3)  # 1
max(1, 2, 3)  # 3
sum([1, 2, 3])  # 6
round(3.14159, 2)  # 3.14

# Type conversion
int("123")  # 123
float("3.14")  # 3.14
str(123)  # "123"
bool(0)  # False
bool(1)  # True
list("abc")  # ['a', 'b', 'c']
tuple([1, 2])  # (1, 2)
set([1, 2, 2])  # {1, 2}

# Sequence operations
len([1, 2, 3])  # 3
sorted([3, 1, 2])  # [1, 2, 3]
reversed([1, 2, 3])  # iterator
all([True, True, False])  # False - all elements truthy?
any([False, False, True])  # True - any element truthy?
enumerate(['a', 'b'])  # [(0, 'a'), (1, 'b')]
zip([1, 2], ['a', 'b'])  # [(1, 'a'), (2, 'b')]

# Functional programming
map(lambda x: x**2, [1, 2, 3])  # [1, 4, 9]
filter(lambda x: x > 0, [-1, 0, 1, 2])  # [1, 2]
from functools import reduce
reduce(lambda x, y: x + y, [1, 2, 3, 4])  # 10

# Object inspection
dir(obj)  # List all attributes/methods
type(obj)  # Get type
isinstance(obj, int)  # Check if obj is int
hasattr(obj, 'attr')  # Check if obj has attribute
getattr(obj, 'attr', default)  # Get attribute safely

# ============================================
# 17. SORTING ALGORITHMS - IMPLEMENT YOURSELF
# ============================================

# Bubble Sort - O(n²)
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Quick Sort - O(n log n) average
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# Merge Sort - O(n log n) always
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# ============================================
# 18. STRING ALGORITHMS - COMMON PATTERNS
# ============================================

# Palindrome check
def is_palindrome(s):
    return s == s[::-1]

def is_palindrome_two_pointer(s):
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

# Anagram check
def is_anagram(s1, s2):
    return sorted(s1) == sorted(s2)

def is_anagram_counter(s1, s2):
    from collections import Counter
    return Counter(s1) == Counter(s2)

# Longest substring without repeating chars
def longest_unique_substring(s):
    char_set = set()
    left = max_len = 0
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_len = max(max_len, right - left + 1)
    return max_len

# String pattern matching - KMP algorithm
def kmp_search(text, pattern):
    def build_lps(pattern):
        lps = [0] * len(pattern)
        length = 0
        i = 1
        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        return lps
    
    lps = build_lps(pattern)
    i = j = 0
    while i < len(text):
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == len(pattern):
            return i - j  # Found at index
        elif i < len(text) and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1

# ============================================
# 19. ADVANCED COLLECTIONS MODULE
# ============================================

from collections import (
    Counter, defaultdict, OrderedDict, 
    deque, namedtuple, ChainMap
)

# Counter - counting hashable objects
count = Counter("mississippi")  # Counter({'i': 4, 's': 4, 'p': 2, 'm': 1})
count.most_common(2)  # [('i', 4), ('s', 4)]
count['i']  # 4

# deque - double-ended queue, O(1) operations on both ends
d = deque([1, 2, 3])
d.append(4)  # Add to right
d.appendleft(0)  # Add to left
d.pop()  # Remove from right
d.popleft()  # Remove from left
d.rotate(1)  # Rotate right
d.rotate(-1)  # Rotate left

# namedtuple - lightweight class alternative
Point = namedtuple('Point', ['x', 'y'])
p = Point(10, 20)
p.x  # 10
p.y  # 20

# ChainMap - combine multiple dicts
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
chain = ChainMap(dict1, dict2)
chain['b']  # 2 (first dict takes precedence)

# ============================================
# 20. FUNCTOOLS - POWERFUL UTILITIES
# ============================================

from functools import (
    lru_cache, cache, partial, reduce,
    wraps, total_ordering, cmp_to_key
)

# lru_cache - memoization decorator
@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# cache - unlimited memoization (Python 3.9+)
@cache
def expensive_function(n):
    return n ** 2

# partial - create function with preset arguments
from functools import partial
multiply = lambda x, y: x * y
double = partial(multiply, 2)
double(5)  # 10

# reduce - fold operation
from functools import reduce
reduce(lambda x, y: x + y, [1, 2, 3, 4])  # 10

# ============================================
# 21. REGEX - TEXT PATTERN MATCHING
# ============================================

import re

# Basic matching
pattern = r'\d+'  # One or more digits
re.search(pattern, "Age: 25")  # Match object
re.findall(r'\d+', "Age: 25, Score: 100")  # ['25', '100']
re.match(r'\d+', "25 years")  # Match only at start
re.fullmatch(r'\d+', "25")  # Match entire string

# Common patterns
r'\d'     # Digit
r'\D'     # Non-digit
r'\w'     # Word character (letter, digit, underscore)
r'\W'     # Non-word character
r'\s'     # Whitespace
r'\S'     # Non-whitespace
r'.'      # Any character except newline
r'^'      # Start of string
r'      # End of string
r'*'      # 0 or more repetitions
r'+'      # 1 or more repetitions
r'?'      # 0 or 1 repetition
r'{n}'    # Exactly n repetitions
r'{n,m}'  # n to m repetitions
r'[abc]'  # Any of a, b, or c
r'[^abc]' # Not a, b, or c
r'(a|b)'  # a or b

# Substitution
re.sub(r'\d+', 'X', "Age: 25")  # "Age: X"

# Groups
match = re.search(r'(\w+)@(\w+)\.(\w+)', "user@example.com")
match.group(0)  # Full match: user@example.com
match.group(1)  # user
match.group(2)  # example
match.groups()  # ('user', 'example', 'com')

# Named groups
pattern = r'(?P<user>\w+)@(?P<domain>\w+\.\w+)'
match = re.search(pattern, "user@example.com")
match.group('user')  # user
match.groupdict()  # {'user': 'user', 'domain': 'example.com'}

# Split
re.split(r'\s+', "Split  on   whitespace")  # ['Split', 'on', 'whitespace']

# ============================================
# 22. DATETIME - TIME OPERATIONS
# ============================================

from datetime import datetime, timedelta, date, time

# Current date/time
now = datetime.now()  # Current datetime
today = date.today()  # Current date
current_time = datetime.now().time()  # Current time

# Creating datetime objects
dt = datetime(2024, 12, 25, 10, 30, 0)  # Year, month, day, hour, min, sec
d = date(2024, 12, 25)
t = time(10, 30, 0)

# Formatting
dt.strftime("%Y-%m-%d %H:%M:%S")  # "2024-12-25 10:30:00"
dt.strftime("%B %d, %Y")  # "December 25, 2024"

# Parsing
datetime.strptime("2024-12-25", "%Y-%m-%d")

# Timedelta - time differences
delta = timedelta(days=7, hours=3, minutes=30)
future = datetime.now() + delta
past = datetime.now() - delta
difference = future - past  # timedelta object

# Common operations
dt.year, dt.month, dt.day  # Extract components
dt.hour, dt.minute, dt.second
dt.weekday()  # 0=Monday, 6=Sunday
dt.isoweekday()  # 1=Monday, 7=Sunday

# ============================================
# 23. BIG O COMPLEXITY - KNOW YOUR COSTS
# ============================================

"""
Time Complexity Reference:
O(1)        - Constant: dict/set lookup, array access
O(log n)    - Logarithmic: binary search, balanced tree operations
O(n)        - Linear: single loop, linear search
O(n log n)  - Linearithmic: efficient sorting (merge sort, quick sort)
O(n²)       - Quadratic: nested loops, bubble sort
O(2^n)      - Exponential: recursive fibonacci (without memo)
O(n!)       - Factorial: permutations

Space Complexity:
- Consider auxiliary space (extra memory used)
- Recursion uses O(n) space for call stack
- Iterative solutions often use O(1) space
"""

# Examples with complexity analysis:

# O(1) - Constant
def get_first(arr):
    return arr[0] if arr else None

# O(n) - Linear
def linear_search(arr, target):
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1

# O(log n) - Logarithmic
def binary_search_recursive(arr, target, left, right):
    if left > right:
        return -1
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

# O(n²) - Quadratic
def bubble_sort_analysis(arr):
    n = len(arr)
    for i in range(n):  # n iterations
        for j in range(n - i - 1):  # n iterations
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# O(n log n) - Linearithmic (best general sorting)
def merge_sort_analysis(arr):
    # Dividing: O(log n) levels
    # Merging at each level: O(n)
    # Total: O(n log n)
    pass

# ============================================
# 24. OPTIMIZATION TECHNIQUES
# ============================================

# 1. Use built-in functions (they're C-optimized)
# SLOW:
result = []
for x in data:
    result.append(x * 2)

# FAST:
result = [x * 2 for x in data]  # List comprehension
result = list(map(lambda x: x * 2, data))  # map function

# 2. Avoid repeated lookups
# SLOW:
for i in range(len(arr)):
    if arr[i] in some_dict:
        some_dict[arr[i]] += 1

# FAST:
for val in arr:
    if val in some_dict:
        some_dict[val] += 1

# 3. Use sets for membership testing
# SLOW: O(n)
if item in list_of_items:  # Linear search
    pass

# FAST: O(1)
if item in set_of_items:  # Hash lookup
    pass

# 4. String concatenation
# SLOW: strings are immutable, creates new string each time
result = ""
for s in strings:
    result += s  # O(n²) overall

# FAST: O(n)
result = "".join(strings)

# 5. Local variable lookups are faster
# SLOW:
for i in range(len(arr)):
    arr.append(some_module.some_function())

# FAST:
append = arr.append  # Cache method
func = some_module.some_function  # Cache function
for i in range(len(arr)):
    append(func())

# 6. Generator expressions for large datasets
# Memory inefficient:
sum([x**2 for x in range(1000000)])  # Creates entire list

# Memory efficient:
sum(x**2 for x in range(1000000))  # Generator, one at a time

# 7. Use defaultdict instead of dict.get()
# OK:
counts = {}
for item in items:
    counts[item] = counts.get(item, 0) + 1

# BETTER:
from collections import defaultdict
counts = defaultdict(int)
for item in items:
    counts[item] += 1

# 8. Multiple comparisons
# SLOW:
if x == 1 or x == 2 or x == 3:
    pass

# FAST:
if x in (1, 2, 3):  # Tuple lookup
    pass

# ============================================
# 25. COMMON INTERVIEW PATTERNS
# ============================================

# Pattern 1: Sliding Window
def max_subarray_sum(arr, k):
    """Find maximum sum of k consecutive elements"""
    max_sum = window_sum = sum(arr[:k])
    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]
        max_sum = max(max_sum, window_sum)
    return max_sum

# Pattern 2: Two Pointers
def remove_duplicates(nums):
    """Remove duplicates from sorted array in-place"""
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1

# Pattern 3: Fast & Slow Pointers
def find_middle(head):
    """Find middle node of linked list"""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

# Pattern 4: Hash Map
def two_sum(nums, target):
    """Find indices of two numbers that add up to target"""
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

# Pattern 5: Stack
def valid_parentheses(s):
    """Check if parentheses are balanced"""
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char in mapping:
            if not stack or stack.pop() != mapping[char]:
                return False
        else:
            stack.append(char)
    return len(stack) == 0

# Pattern 6: BFS (Level-order)
def level_order(root):
    """Level order traversal of binary tree"""
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result

# Pattern 7: DFS (Recursive)
def max_depth(root):
    """Maximum depth of binary tree"""
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

# Pattern 8: Backtracking
def subsets(nums):
    """Generate all subsets"""
    result = []
    def backtrack(start, path):
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    backtrack(0, [])
    return result

# Pattern 9: Dynamic Programming
def coin_change(coins, amount):
    """Minimum coins needed to make amount"""
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1

# Pattern 10: Binary Search variations
def search_rotated(nums, target):
    """Search in rotated sorted array"""
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        # Left half is sorted
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        # Right half is sorted
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1

# ============================================
# 26. TESTING - WRITE PRODUCTION CODE
# ============================================

# Unit testing with unittest
import unittest

class TestMathFunctions(unittest.TestCase):
    def setUp(self):
        """Run before each test"""
        self.data = [1, 2, 3, 4, 5]
    
    def tearDown(self):
        """Run after each test"""
        pass
    
    def test_sum(self):
        self.assertEqual(sum(self.data), 15)
    
    def test_empty_list(self):
        self.assertEqual(sum([]), 0)
    
    def test_raises_exception(self):
        with self.assertRaises(TypeError):
            sum([1, "2"])

# pytest (more modern, easier)
def test_function():
    assert 2 + 2 == 4
    assert "hello".upper() == "HELLO"

def test_with_fixture():
    data = [1, 2, 3]
    assert len(data) == 3

# ============================================
# 27. COMMON PITFALLS & GOTCHAS
# ============================================

# Pitfall 1: Mutable default arguments
def bad_append(item, lst=[]):  # BUG! List persists between calls
    lst.append(item)
    return lst

def good_append(item, lst=None):  # FIX
    if lst is None:
        lst = []
    lst.append(item)
    return lst

# Pitfall 2: Late binding closures
def bad_closures():
    funcs = []
    for i in range(3):
        funcs.append(lambda: i)  # All will return 2!
    return funcs

def good_closures():
    funcs = []
    for i in range(3):
        funcs.append(lambda x=i: x)  # Capture i's value
    return funcs

# Pitfall 3: Shallow vs deep copy
import copy
original = [[1, 2], [3, 4]]
shallow = original[:]  # Only copies outer list
shallow[0][0] = 999  # Affects original!

deep = copy.deepcopy(original)  # Copies everything
deep[0][0] = 999  # Doesn't affect original

# Pitfall 4: Integer division
5 / 2   # 2.5 (true division)
5 // 2  # 2 (floor division)
-5 // 2 # -3 (floors toward negative infinity!)

# Pitfall 5: Dict iteration while modifying
d = {'a': 1, 'b': 2, 'c': 3}
# BAD:
# for key in d:
#     if d[key] == 2:
#         del d[key]  # RuntimeError!

# GOOD:
for key in list(d.keys()):  # Create list copy
    if d[key] == 2:
        del d[key]

# Pitfall 6: is vs ==
a = [1, 2, 3]
b = [1, 2, 3]
a == b  # True (same value)
a is b  # False (different objects)

# Small integers are cached
x = 256
y = 256
x is y  # True (same object, Python caches -5 to 256)

x = 257
y = 257
x is y  # False (different objects)

# ============================================
# 28. MEMORY MANAGEMENT & PERFORMANCE
# ============================================

# Measure memory usage
import sys
a = [1, 2, 3, 4, 5]
sys.getsizeof(a)  # Size in bytes

# Generators vs Lists (memory)
# List: stores all values in memory
list_comp = [x**2 for x in range(1000000)]  # ~8MB

# Generator: generates values on-demand
gen_exp = (x**2 for x in range(1000000))  # ~120 bytes

# Profile code performance
import timeit
timeit.timeit('"-".join(str(n) for n in range(100))', number=10000)

# Context managers for resource management
class FileManager:
    def __init__(self, filename):
        self.filename = filename
    
    def __enter__(self):
        self.file = open(self.filename, 'r')
        return self.file
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()

# Using context manager
with FileManager('file.txt') as f:
    content = f.read()

# Simpler with contextlib
from contextlib import contextmanager

@contextmanager
def file_manager(filename):
    f = open(filename, 'r')
    try:
        yield f
    finally:
        f.close()

# ============================================
# 29. MULTITHREADING & MULTIPROCESSING
# ============================================

# Threading - for I/O-bound tasks
import threading

def worker(num):
    print(f"Worker {num} starting")
    # Do work here
    print(f"Worker {num} finished")

threads = []
for i in range(5):
    t = threading.Thread(target=worker, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()  # Wait for all threads to complete

# Multiprocessing - for CPU-bound tasks
from multiprocessing import Process, Pool

def cpu_intensive(n):
    return sum(i * i for i in range(n))

# Using Process
p = Process(target=cpu_intensive, args=(1000000,))
p.start()
p.join()

# Using Pool for parallel execution
with Pool(processes=4) as pool:
    results = pool.map(cpu_intensive, [1000000, 2000000, 3000000])

# ============================================
# 30. INTERVIEW TIPS & BEST PRACTICES
# ============================================

"""
INTERVIEW STRATEGY:

1. UNDERSTAND THE PROBLEM
   - Ask clarifying questions
   - Confirm input/output format
   - Ask about edge cases
   - Discuss constraints (time/space)

2. PLAN YOUR APPROACH
   - Think of brute force first
   - Identify patterns (two pointers, sliding window, etc.)
   - Consider data structures (hash map, heap, etc.)
   - Discuss trade-offs

3. CODE CLEARLY
   - Use meaningful variable names
   - Write modular code (helper functions)
   - Handle edge cases
   - Add comments for complex logic

4. TEST YOUR CODE
   - Walk through with example
   - Test edge cases: empty input, single element, duplicates
   - Check boundary conditions
   - Consider invalid inputs

5. OPTIMIZE
   - Analyze time/space complexity
   - Discuss potential improvements
   - Refactor if needed

COMMON MISTAKES TO AVOID:
- Rushing to code without planning
- Not considering edge cases
- Poor variable naming
- Not testing the solution
- Ignoring interviewer hints
- Getting stuck on one approach

EDGE CASES TO ALWAYS CONSIDER:
- Empty input ([], "", {}, None)
- Single element
- Duplicates
- Negative numbers
- Very large numbers (overflow)
- Special characters in strings
- Null/None values
"""

# ============================================
# 31. QUICK REFERENCE - ONE-LINERS
# ============================================

# Swap variables
a, b = b, a

# Reverse list/string
arr[::-1]

# Flatten 2D list
flat = [item for sublist in matrix for item in sublist]

# Remove duplicates while preserving order
list(dict.fromkeys(arr))

# Most common element
from collections import Counter
Counter(arr).most_common(1)[0][0]

# Merge two dicts (Python 3.9+)
{**dict1, **dict2}
dict1 | dict2

# Check if all elements are unique
len(arr) == len(set(arr))

# Create dict from two lists
dict(zip(keys, values))

# Transpose matrix
list(zip(*matrix))

# Get all indices of an element
[i for i, x in enumerate(arr) if x == target]

# Chunk list into n-sized pieces
[arr[i:i+n] for i in range(0, len(arr), n)]

# Cartesian product
[(x, y) for x in list1 for y in list2]

# Check if string is numeric
s.isdigit()  # "123" -> True
s.isnumeric()  # "123" -> True
s.isalpha()  # "abc" -> True
s.isalnum()  # "abc123" -> True

"""
END OF GUIDE

YOU NOW HAVE:
✓ All basic data structures
✓ Common algorithms & patterns
✓ Time/space complexity knowledge
✓ Optimization techniques
✓ Interview strategies
✓ Edge case handling
✓ Production-ready practices

PRACTICE PLATFORMS:
- LeetCode
- HackerRank
- CodeSignal
- InterviewBit

NEXT STEPS:
1. Practice 2-3 problems daily
2. Focus on pattern recognition
3. Time yourself (45 min per problem)
4. Review multiple solutions
5. Understand WHY, not just WHAT

GOOD LUCK! 🚀
"""