# Complete Software Engineering Revision Notes
### Python • DSA • JavaScript • React • Next.js • Backend • Databases • DevOps • AI Engineering

---

# TABLE OF CONTENTS

1. Programming Fundamentals – Python
2. JavaScript
3. DSA and Problem-Solving
4. HTML
5. CSS
6. Web Fundamentals
7. React.js
8. Next.js
9. Tailwind CSS and UI Libraries
10. Redux Toolkit
11. Node.js
12. Express.js
13. Flask and FastAPI
14. REST API Development
15. GraphQL
16. Socket.IO and Real-Time Systems
17. SQL and PostgreSQL
18. MongoDB and Mongoose
19. Prisma ORM
20. Redis
21. Authentication
22. Web Security
23. Git and GitHub
24. Docker
25. GitHub Actions and CI/CD
26. Deployment and Production
27. AI and LLM Fundamentals
28. AI Application Development
29. AI Agents
30. MCP
31. n8n Automation
32. Software Design and Architecture
33. Testing and Debugging
34. Computer Science Fundamentals
35. Practical Projects

---

# 1. PYTHON

## 1.1 What is Python?

Python is a high-level, interpreted, general-purpose programming language.

It is commonly used for:
- Backend development
- Automation
- Data science
- Artificial intelligence
- Machine learning
- Scripting
- API development

Python emphasizes readability and simple syntax.

```python
print("Hello World")
```

## 1.2 Variables

Variables store values.

```python
name = "John"
age = 25
salary = 35000
is_active = True
```

Python is dynamically typed. We don't need to declare the variable's type.

```python
x = 10
x = "Hello"
```

## 1.3 Data Types

| Type | Example | Description |
|---|---|---|
| int | 10 | Integer |
| float | 10.5 | Decimal |
| str | "Hello" | String |
| bool | True | Boolean |
| list | [1, 2, 3] | Mutable collection |
| tuple | (1, 2, 3) | Immutable collection |
| set | {1, 2, 3} | Unique elements |
| dict | {"a": 1} | Key-value pairs |
| NoneType | None | Absence of a value |

Check the type:

```python
x = 10
print(type(x))
```

## 1.4 Type Conversion

```python
x = "10"

a = int(x)
b = float(x)
c = str(100)
d = bool(1)
```

Common conversions:

```python
int()
float()
str()
bool()
list()
tuple()
set()
dict()
```

## 1.5 Operators

Arithmetic:

```python
a + b
a - b
a * b
a / b
a // b    # Floor division
a % b     # Modulus
a ** b    # Power
```

Comparison:

```python
==
!=
>
<
>=
<=
```

Logical:

```python
and
or
not
```

Membership:

```python
"a" in "apple"
5 in [1, 5, 10]
```

Identity:

```python
a is b
a is not b
```

`==` compares values. `is` checks whether two references point to the same object.

## 1.6 Conditional Statements

```python
age = 20

if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")
```

## 1.7 Loops

For loop:

```python
for i in range(5):
    print(i)
```

While loop:

```python
i = 0

while i < 5:
    print(i)
    i += 1
```

Loop controls:

```python
break       # Exit loop
continue    # Skip current iteration
pass        # Placeholder
```

## 1.8 Functions

Functions are reusable blocks of code.

```python
def add(a, b):
    return a + b

result = add(10, 20)
```

Default arguments:

```python
def greet(name="Guest"):
    return f"Hello {name}"
```

Keyword arguments:

```python
def user(name, age):
    print(name, age)

user(age=25, name="John")
```

Variable-length arguments:

```python
def total(*numbers):
    return sum(numbers)

def details(**data):
    print(data)
```

- `*args`: Collects positional arguments into a tuple.
- `**kwargs`: Collects keyword arguments into a dictionary.

## 1.9 Strings

Strings are immutable sequences of characters.

```python
text = "Hello World"

text.lower()
text.upper()
text.title()
text.strip()
text.replace("World", "Python")
text.split()
text.startswith("Hello")
text.endswith("World")
text.find("World")
```

String slicing:

```python
text[0:5]
text[:5]
text[6:]
text[::-1]
```

String formatting:

```python
name = "John"
age = 25

print(f"{name} is {age} years old")
```

Remember: strings are immutable. String methods return new strings instead of modifying the original.

## 1.10 Lists

Lists are ordered and mutable collections.

```python
numbers = [10, 20, 30]
```

Important methods:

```python
numbers.append(40)
numbers.extend([50, 60])
numbers.insert(0, 5)
numbers.remove(20)
numbers.pop()
numbers.sort()
numbers.reverse()
numbers.index(30)
numbers.count(10)
numbers.copy()
numbers.clear()
```

Access elements:

```python
numbers[0]
numbers[-1]
numbers[1:3]
```

List comprehension:

```python
squares = [x * x for x in range(5)]
```

With condition:

```python
even = [x for x in range(10) if x % 2 == 0]
```

## 1.11 Tuples

Tuples are ordered and immutable.

```python
coordinates = (10, 20)
```

Access:

```python
coordinates[0]
```

Unpacking:

```python
x, y = coordinates
```

Use tuples when the collection should not be modified.

## 1.12 Sets

Sets store unique values.

```python
numbers = {1, 2, 3, 3}

print(numbers)  # {1, 2, 3}
```

Methods:

```python
numbers.add(4)
numbers.remove(2)
numbers.discard(10)
numbers.pop()
numbers.clear()
```

Set operations:

```python
a = {1, 2, 3}
b = {3, 4, 5}

a | b   # Union
a & b   # Intersection
a - b   # Difference
a ^ b   # Symmetric difference
```

Sets are useful for duplicate removal and fast membership checks.

## 1.13 Dictionaries

Dictionaries store key-value pairs.

```python
user = {
    "name": "John",
    "age": 25
}
```

Access:

```python
user["name"]
user.get("age")
```

Modification:

```python
user["age"] = 26
user["city"] = "Hyderabad"

user.update({"active": True})
user.pop("age")
```

Iteration:

```python
for key, value in user.items():
    print(key, value)
```

Important methods:

```python
keys()
values()
items()
get()
update()
pop()
setdefault()
```

## 1.14 Lambda, Map, Filter and Reduce

Lambda creates a small anonymous function.

```python
square = lambda x: x * x
```

Map transforms each element.

```python
numbers = [1, 2, 3]

result = list(map(lambda x: x * 2, numbers))
```

Filter selects elements.

```python
result = list(filter(lambda x: x % 2 == 0, numbers))
```

Reduce combines elements into one value.

```python
from functools import reduce

result = reduce(lambda a, b: a + b, numbers)
```

## 1.15 Scope

Python follows the LEGB rule:

1. Local
2. Enclosing
3. Global
4. Built-in

```python
x = 10

def example():
    x = 20
    print(x)

example()
print(x)
```

Use `global` to modify a global variable and `nonlocal` to modify a variable in an enclosing function.

## 1.16 OOP in Python

OOP means Object-Oriented Programming.

It organizes code around objects that contain data and behavior.

Class:

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}")
```

Object:

```python
person = Person("John", 25)
person.introduce()
```

Four main OOP principles:

### Encapsulation
Combining data and methods inside a class and controlling access to internal state.

### Inheritance
One class inherits properties and methods from another class.

```python
class Animal:
    def speak(self):
        print("Sound")

class Dog(Animal):
    pass
```

### Polymorphism
Different classes can provide different implementations of the same method.

### Abstraction
Hiding implementation details and exposing only necessary functionality.

Python supports abstraction through the `abc` module.

Other important concepts:

- Instance variables
- Class variables
- Instance methods
- Class methods
- Static methods
- Method overriding
- Multiple inheritance
- Composition

## 1.17 Exception Handling

```python
try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Execution completed")
```

Raise exceptions:

```python
raise ValueError("Invalid input")
```

Custom exceptions:

```python
class InvalidAgeError(Exception):
    pass
```

## 1.18 File Handling

```python
with open("data.txt", "r") as file:
    content = file.read()
```

Modes:

- `r`: Read
- `w`: Write and overwrite
- `a`: Append
- `x`: Create
- `rb`: Read binary

The `with` statement automatically closes the file.

## 1.19 Iterators and Generators

An iterator produces values one at a time.

A generator is a convenient way to create an iterator using `yield`.

```python
def numbers():
    yield 1
    yield 2
    yield 3

for number in numbers():
    print(number)
```

Generators are memory-efficient when processing large sequences.

## 1.20 Decorators

A decorator wraps a function to add functionality without changing its original implementation.

```python
def decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@decorator
def greet():
    print("Hello")
```

Common uses:

- Logging
- Authentication
- Timing
- Caching
- Access control

## 1.21 Modules and Virtual Environments

A module is a Python file containing reusable code.

```python
import math
from math import sqrt
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

Install packages:

```bash
pip install fastapi
pip freeze > requirements.txt
```

## 1.22 Important Python Interview Points

- List vs tuple: mutable vs immutable.
- Set vs dictionary: unique values vs key-value pairs.
- `is` vs `==`: identity vs equality.
- Shallow copy vs deep copy: nested objects may still be shared in a shallow copy.
- Iterator vs generator: a generator is a convenient iterator implementation.
- `yield` vs `return`: yield suspends a generator; return ends the function.
- `*args` vs `**kwargs`: positional vs keyword arguments.
- Mutable default arguments: avoid using mutable objects as default parameter values.
- Python is dynamically typed and uses automatic memory management.
- The GIL in standard CPython limits simultaneous execution of Python bytecode by multiple threads, though threads can still help with I/O-bound tasks.

---

# 2. JAVASCRIPT

## 2.1 What is JavaScript?

JavaScript is a programming language primarily used to build interactive web applications.

It runs in browsers and outside browsers through environments such as Node.js.

## 2.2 Variables

```javascript
var a = 10;
let b = 20;
const c = 30;
```

| Keyword | Scope | Reassignment | Redeclaration |
|---|---|---|---|
| var | Function | Yes | Yes |
| let | Block | Yes | No |
| const | Block | No | No |

Prefer `const` by default and `let` when reassignment is required.

A `const` object can still have its properties changed. The binding itself cannot be reassigned.

## 2.3 Data Types

Primitive:

- String
- Number
- Boolean
- Undefined
- Null
- BigInt
- Symbol

Non-primitive:

- Object
- Array
- Function

```javascript
typeof "Hello"; // string
typeof 10;      // number
typeof true;    // boolean
```

Important: `typeof null` returns `"object"` due to a historical JavaScript behavior.

## 2.4 Type Conversion

```javascript
Number("10");
String(100);
Boolean(1);
parseInt("10");
parseFloat("10.5");
```

JavaScript also performs implicit type coercion.

```javascript
"5" + 2; // "52"
"5" - 2; // 3
```

Prefer explicit conversion when possible.

## 2.5 Equality

```javascript
5 == "5";  // true
5 === "5"; // false
```

- `==`: Allows type coercion.
- `===`: Strict equality.

Prefer `===`.

## 2.6 Truthy and Falsy Values

Falsy values:

```javascript
false
0
-0
0n
""
null
undefined
NaN
```

Other values are generally truthy, including empty arrays and empty objects.

## 2.7 Functions

```javascript
function add(a, b) {
    return a + b;
}
```

Function expression:

```javascript
const add = function(a, b) {
    return a + b;
};
```

Arrow function:

```javascript
const add = (a, b) => a + b;
```

## 2.8 Arrays

```javascript
const numbers = [1, 2, 3];
```

Important methods:

```javascript
push()
pop()
shift()
unshift()
slice()
splice()
map()
filter()
reduce()
find()
findIndex()
some()
every()
includes()
indexOf()
sort()
reverse()
```

Difference:

- `slice()` returns a portion without modifying the original.
- `splice()` modifies the original array.
- `map()` transforms elements.
- `filter()` selects elements.
- `reduce()` combines elements into one result.

Example:

```javascript
const numbers = [1, 2, 3, 4];

const doubled = numbers.map(n => n * 2);
const even = numbers.filter(n => n % 2 === 0);
const sum = numbers.reduce((a, b) => a + b, 0);
```

## 2.9 Objects

```javascript
const user = {
    name: "John",
    age: 25
};

console.log(user.name);
console.log(user["age"]);
```

Add and modify:

```javascript
user.city = "Hyderabad";
user.age = 26;
```

Useful methods:

```javascript
Object.keys(user);
Object.values(user);
Object.entries(user);
Object.assign({}, user);
```

## 2.10 Destructuring

```javascript
const user = {
    name: "John",
    age: 25
};

const { name, age } = user;
```

Array destructuring:

```javascript
const [a, b] = [10, 20];
```

## 2.11 Spread and Rest

Spread:

```javascript
const a = [1, 2];
const b = [...a, 3, 4];
```

Rest:

```javascript
function total(...numbers) {
    return numbers.reduce((a, b) => a + b, 0);
}
```

Spread creates a shallow copy when used with arrays or objects.

## 2.12 Scope and Hoisting

Scopes:

- Global
- Function
- Block

Hoisting means declarations are processed before code execution.

Important:
- `var` is hoisted and initialized with `undefined`.
- `let` and `const` are hoisted but cannot be accessed before initialization because of the temporal dead zone.
- Function declarations can generally be called before their declaration.

## 2.13 Closures

A closure happens when a function remembers variables from its surrounding lexical scope.

```javascript
function counter() {
    let count = 0;

    return function() {
        count++;
        return count;
    };
}

const increment = counter();

console.log(increment()); // 1
console.log(increment()); // 2
```

Uses:
- Data privacy
- Function factories
- Event handlers
- Maintaining state

## 2.14 `this` Keyword

`this` refers to a value determined by how a function is called.

```javascript
const user = {
    name: "John",
    greet() {
        console.log(this.name);
    }
};
```

Arrow functions do not create their own `this`; they inherit it from the surrounding scope.

## 2.15 Prototypes and Classes

JavaScript uses prototype-based inheritance.

```javascript
class Animal {
    constructor(name) {
        this.name = name;
    }

    speak() {
        console.log("Sound");
    }
}

class Dog extends Animal {
    speak() {
        console.log("Bark");
    }
}
```

`extends` establishes inheritance, while `super()` calls the parent constructor.

## 2.16 Asynchronous JavaScript

JavaScript handles asynchronous operations without blocking the main execution flow.

Callback:

```javascript
setTimeout(() => {
    console.log("Completed");
}, 1000);
```

Promise:

```javascript
const promise = new Promise((resolve, reject) => {
    resolve("Success");
});
```

Promise methods:

```javascript
then()
catch()
finally()
```

Async/await:

```javascript
async function getData() {
    try {
        const response = await fetch("/api/users");
        const data = await response.json();

        return data;
    } catch (error) {
        console.error(error);
    }
}
```

`await` pauses the current async function until the promise settles. It does not block the entire JavaScript runtime.

## 2.17 Event Loop

Important concepts:

- Call stack
- Web APIs or runtime APIs
- Task queue
- Microtask queue
- Event loop

Promise callbacks generally run as microtasks.

Timers and many event callbacks run as tasks.

The event loop coordinates when queued callbacks are executed.

## 2.18 DOM Manipulation

DOM means Document Object Model.

It represents the HTML document as a tree of objects.

```javascript
const heading = document.querySelector("h1");

heading.textContent = "Hello";
heading.style.color = "red";
```

Other methods:

```javascript
getElementById()
querySelector()
querySelectorAll()
createElement()
appendChild()
remove()
```

Events:

```javascript
button.addEventListener("click", () => {
    console.log("Clicked");
});
```

Event delegation uses a parent element to handle events from its children.

## 2.19 Local Storage and Session Storage

```javascript
localStorage.setItem("name", "John");

const name = localStorage.getItem("name");

localStorage.removeItem("name");
localStorage.clear();
```

- Local storage persists until removed.
- Session storage is limited to the browser tab's session.
- Both store strings.
- Do not store sensitive authentication secrets in local storage without carefully considering XSS risks.

## 2.20 Important JavaScript Interview Points

- `null` vs `undefined`.
- `var` vs `let` vs `const`.
- `==` vs `===`.
- Synchronous vs asynchronous execution.
- Promise vs callback.
- Promise vs async/await.
- Closure and lexical scope.
- Shallow copy vs deep copy.
- Event bubbling vs capturing.
- Event delegation.
- Debouncing vs throttling.
- `map()` vs `forEach()`.
- `slice()` vs `splice()`.
- Prototype vs class.
- Microtask vs task queue.

---

# 3. DSA AND PROBLEM-SOLVING

## 3.1 What is DSA?

DSA stands for Data Structures and Algorithms.

- Data structures organize information.
- Algorithms define how to process information.

## 3.2 Time Complexity

Time complexity describes how an algorithm's running time grows as input size increases.

| Complexity | Meaning | Example |
|---|---|---|
| O(1) | Constant | Array index access |
| O(log n) | Logarithmic | Binary search |
| O(n) | Linear | Single traversal |
| O(n log n) | Linearithmic | Merge sort |
| O(n²) | Quadratic | Nested loops |
| O(2ⁿ) | Exponential | Some brute-force recursive solutions |

Big O describes growth, not exact execution time.

## 3.3 Space Complexity

Space complexity describes how additional memory requirements grow with input size.

Examples:
- A few variables: O(1)
- An additional array of size n: O(n)
- A recursive call stack of depth n: O(n)

## 3.4 Arrays

Arrays store elements in an ordered sequence.

Common operations:

- Access by index: O(1)
- Search: O(n)
- Append: amortized O(1)
- Insert/delete in the middle: O(n)

In Python, lists are dynamic arrays.

```python
arr = [10, 20, 30]

arr.append(40)
arr.pop()
arr[0]
```

## 3.5 Strings

Strings represent sequences of characters.

Common operations:
- Traversal
- Slicing
- Searching
- Reversal
- Character counting
- Substring extraction

Python strings are immutable.

## 3.6 Hashing

Hashing allows efficient lookup using keys.

Python structures:
- Dictionary: key-value mapping.
- Set: unique values.

Average-case complexity for lookup, insertion and deletion is O(1), though worst-case behavior can be worse.

Frequency counting:

```python
freq = {}

for value in arr:
    freq[value] = freq.get(value, 0) + 1
```

Use hashing when you need:
- Fast lookup
- Duplicate detection
- Frequency counting
- Pair matching
- Grouping

## 3.7 Two Pointers

Two pointers use two positions to process a sequence efficiently.

Common approaches:

1. Opposite directions: start and end.
2. Same direction: slow and fast pointers.
3. Sliding pointers: maintain a valid range.

Useful for:
- Sorted pair problems
- Palindrome checking
- Removing duplicates
- Moving zeroes
- Partitioning

## 3.8 Sliding Window

Sliding window maintains a range over an array or string.

Fixed-size window:
- Maintain a window of size K.
- Add the incoming element.
- Remove the outgoing element.

Variable-size window:
- Expand the right pointer.
- Shrink the left pointer when the condition is violated.

Useful for:
- Maximum/minimum window sums
- Longest substring
- Shortest valid subarray
- Frequency-based substring problems

## 3.9 Prefix Sum

Prefix sums store cumulative totals.

For an array:

`prefix[i] = arr[0] + ... + arr[i]`

Range sum from L to R:

`prefix[R] - prefix[L - 1]`

If L is zero, the range sum is simply `prefix[R]`.

Useful for:
- Repeated range queries
- Subarray sums
- Equilibrium index
- Cumulative calculations

## 3.10 Binary Search

Binary search works on sorted or suitably monotonic search spaces.

Basic method:

1. Set left and right boundaries.
2. Find the middle.
3. Compare the middle value with the target.
4. Eliminate half of the search space.
5. Repeat.

Complexity: O(log n).

Useful for:
- Finding an element
- First and last occurrence
- Search insertion position
- Rotated sorted arrays
- Binary search on answer

## 3.11 Sorting

| Algorithm | Average Time | Worst Time |
|---|---|---|
| Bubble sort | O(n²) | O(n²) |
| Selection sort | O(n²) | O(n²) |
| Insertion sort | O(n²) | O(n²) |
| Merge sort | O(n log n) | O(n log n) |
| Quick sort | O(n log n) | O(n²) |

Python:

```python
arr.sort()       # Modifies original list
sorted_arr = sorted(arr)  # Creates a new list
```

Custom sorting:

```python
users.sort(key=lambda user: user["age"])
```

## 3.12 Matrices

A matrix is a two-dimensional collection.

Common patterns:
- Row traversal
- Column traversal
- Diagonal traversal
- Transpose
- Rotation
- Spiral traversal

Python:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

rows = len(matrix)
cols = len(matrix[0])
```

## 3.13 Linked Lists

A linked list consists of nodes.

Each node contains:
- Data
- Reference to the next node

Types:
- Singly linked list
- Doubly linked list
- Circular linked list

Common patterns:
- Traversal
- Reversal
- Fast and slow pointers
- Cycle detection
- Finding middle
- Merging sorted lists

Unlike arrays, linked lists do not provide constant-time indexed access.

## 3.14 Stack

Stack follows LIFO: Last In, First Out.

Operations:
- Push
- Pop
- Peek

Python:

```python
stack = []

stack.append(10)
stack.append(20)

stack.pop()
```

Common uses:
- Parentheses validation
- Undo functionality
- Function call stack
- Expression evaluation
- Monotonic stack patterns

## 3.15 Queue

Queue follows FIFO: First In, First Out.

Python:

```python
from collections import deque

queue = deque()

queue.append(10)
queue.append(20)

queue.popleft()
```

Uses:
- Task scheduling
- Request processing
- BFS
- Message queues

## 3.16 Recursion

Recursion occurs when a function calls itself.

Every recursive solution needs:
- Base condition
- Recursive call
- Progress toward the base condition

```python
def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)
```

The call stack stores active recursive calls.

## 3.17 Backtracking

Backtracking explores possible choices and reverses choices when necessary.

General pattern:

1. Choose.
2. Explore.
3. Undo the choice.

Useful for:
- Subsets
- Permutations
- Combinations
- Simple path exploration

## 3.18 Greedy Algorithms

Greedy algorithms make the best available local choice at each step.

They work only when local choices can lead to a globally optimal solution.

Examples:
- Activity selection
- Interval scheduling
- Some coin-change systems
- Jump Game

Do not assume every optimization problem can be solved greedily.

## 3.19 Trees and BST

A tree is a hierarchical data structure.

Terminology:
- Root
- Parent
- Child
- Leaf
- Height
- Depth
- Subtree

Binary tree: Each node has at most two children.

Traversals:
- Preorder: Root, Left, Right
- Inorder: Left, Root, Right
- Postorder: Left, Right, Root
- Level order: Level by level

Binary Search Tree:

- Left subtree values are smaller.
- Right subtree values are larger.
- Inorder traversal produces sorted values when the BST ordering is valid.

## 3.20 Heap

A heap is a specialized tree-based structure.

- Min heap: Smallest value at the top.
- Max heap: Largest value at the top.

Python's `heapq` implements a min heap.

```python
import heapq

numbers = [5, 2, 8, 1]

heapq.heapify(numbers)

smallest = heapq.heappop(numbers)
```

Useful for:
- Top K elements
- Priority scheduling
- Finding minimum/maximum efficiently

## 3.21 Bit Manipulation

Bit manipulation operates directly on binary representations.

Operators:

| Operator | Meaning |
|---|---|
| & | AND |
| \| | OR |
| ^ | XOR |
| ~ | NOT |
| << | Left shift |
| >> | Right shift |

Useful identities:

```python
n & 1                 # Check odd/even
n & (n - 1)           # Remove lowest set bit
n & (n - 1) == 0      # Check positive power of two
```

XOR properties:
- `a ^ a = 0`
- `a ^ 0 = a`
- XOR is commutative and associative.

## 3.22 Mathematics

Important concepts:
- Prime numbers
- Sieve of Eratosthenes
- GCD
- LCM
- Euclidean algorithm
- Factorials
- Fibonacci
- Modular arithmetic
- Binary and decimal conversion

Python:

```python
import math

math.gcd(12, 18)
math.lcm(12, 18)
```

## 3.23 Dynamic Programming – 1D

Dynamic Programming solves problems by storing results of overlapping subproblems.

Two approaches:

### Memoization
Top-down recursion with caching.

```python
from functools import lru_cache

@lru_cache(None)
def fib(n):
    if n <= 1:
        return n

    return fib(n - 1) + fib(n - 2)
```

### Tabulation
Bottom-up calculation using a table or array.

```python
def fib(n):
    if n <= 1:
        return n

    dp = [0] * (n + 1)

    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    return dp[n]
```

Typical 1D DP concepts:
- Fibonacci
- Climbing stairs
- Minimum cost climbing stairs
- Frog jump
- House robber
- Maximum sum of non-adjacent elements
- Basic coin change
- Longest increasing subsequence

General DP process:

1. Identify the state.
2. Identify the transition.
3. Define base cases.
4. Choose memoization or tabulation.
5. Determine time and space complexity.

**DSA revision goal:** Understand patterns, recognize when to apply them, know common Python implementations and explain complexity. We do not need hundreds of coding questions.

---

# 4. HTML

## 4.1 What is HTML?

HTML stands for HyperText Markup Language.

It defines the structure and content of web pages.

Basic structure:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Website</title>
</head>
<body>
    <h1>Hello World</h1>
    <p>Welcome to my website.</p>
</body>
</html>
```

## 4.2 Common Elements

Headings:

```html
<h1>Main Heading</h1>
<h2>Subheading</h2>
```

Text:

```html
<p>Paragraph</p>
<strong>Important</strong>
<em>Emphasis</em>
```

Links:

```html
<a href="https://example.com">Visit</a>
```

Images:

```html
<img src="image.jpg" alt="Description">
```

Lists:

```html
<ul>
    <li>Apple</li>
    <li>Orange</li>
</ul>
```

Forms:

```html
<form>
    <label for="email">Email</label>
    <input id="email" type="email" required>
    <button type="submit">Submit</button>
</form>
```

## 4.3 Semantic HTML

Semantic elements describe their purpose.

- header
- nav
- main
- section
- article
- aside
- footer

Benefits:
- Accessibility
- SEO
- Readability
- Better document structure

## 4.4 HTML Forms

Important attributes:

- `type`
- `name`
- `value`
- `required`
- `placeholder`
- `min`
- `max`
- `pattern`
- `autocomplete`

HTML validation improves usability but does not replace server-side validation.

## 4.5 Accessibility

Important practices:
- Use semantic HTML.
- Add meaningful alt text.
- Associate labels with inputs.
- Support keyboard navigation.
- Maintain adequate contrast.
- Use ARIA only when native HTML semantics are insufficient.

## 4.6 SEO Basics

- Meaningful page titles
- Meta descriptions
- Semantic headings
- Descriptive URLs
- Image alt text
- Mobile-friendly design
- Appropriate canonical URLs

---

# 5. CSS

## 5.1 What is CSS?

CSS stands for Cascading Style Sheets.

It controls the appearance and layout of HTML elements.

```css
h1 {
    color: blue;
    font-size: 32px;
}
```

## 5.2 Selectors

```css
p { }
.className { }
#idName { }
div p { }
div > p { }
button:hover { }
```

Types:
- Element selector
- Class selector
- ID selector
- Attribute selector
- Pseudo-class
- Pseudo-element
- Descendant selector
- Child selector

## 5.3 Specificity

CSS specificity determines which declaration wins when rules conflict.

General priority:

1. Inline styles
2. ID selectors
3. Class, attribute and pseudo-class selectors
4. Element and pseudo-element selectors

`!important` overrides normal declarations and should be used sparingly.

The cascade also considers origin, importance and source order.

## 5.4 Box Model

Every element consists of:

- Content
- Padding
- Border
- Margin

```css
* {
    box-sizing: border-box;
}
```

With `border-box`, declared width and height include padding and border.

## 5.5 Display

Common values:

```css
display: block;
display: inline;
display: inline-block;
display: flex;
display: grid;
display: none;
```

## 5.6 Positioning

```css
position: static;
position: relative;
position: absolute;
position: fixed;
position: sticky;
```

- Relative: Positioned relative to its normal position.
- Absolute: Positioned relative to its nearest positioned ancestor.
- Fixed: Positioned relative to the viewport.
- Sticky: Switches between normal and stuck positioning based on scroll.

## 5.7 Flexbox

Flexbox is primarily one-dimensional.

```css
.container {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 20px;
}
```

Important properties:

Container:
- flex-direction
- justify-content
- align-items
- flex-wrap
- gap
- align-content

Children:
- flex
- flex-grow
- flex-shrink
- flex-basis
- align-self
- order

## 5.8 CSS Grid

Grid is primarily two-dimensional.

```css
.container {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
}
```

Important properties:
- grid-template-columns
- grid-template-rows
- grid-column
- grid-row
- grid-area
- gap
- place-items

## 5.9 Responsive Design

Responsive design adapts layouts to different screen sizes.

```css
@media (max-width: 768px) {
    .container {
        grid-template-columns: 1fr;
    }
}
```

Common approaches:
- Mobile-first design
- Flexible layouts
- Relative units
- Media queries
- Responsive images

## 5.10 CSS Units

Absolute:
- px

Relative:
- %
- em
- rem
- vw
- vh
- vmin
- vmax

`rem` is relative to the root font size; `em` depends on the relevant element's font sizing context.

## 5.11 Pseudo-classes and Pseudo-elements

```css
button:hover { }
input:focus { }
li:first-child { }

p::before { }
p::after { }
p::first-letter { }
```

## 5.12 Transitions and Animations

Transition:

```css
button {
    transition: background-color 0.3s ease;
}
```

Animation:

```css
@keyframes move {
    from {
        transform: translateX(0);
    }

    to {
        transform: translateX(100px);
    }
}
```

---

# 6. WEB FUNDAMENTALS

## 6.1 Client-Server Architecture

The client sends a request to the server.

The server processes the request and returns a response.

Example:

1. User opens a website.
2. Browser sends an HTTP request.
3. Server processes it.
4. Server returns HTML, JSON or another resource.
5. Browser displays the result.

## 6.2 HTTP

HTTP stands for HyperText Transfer Protocol.

Common methods:

| Method | Purpose |
|---|---|
| GET | Retrieve data |
| POST | Create or submit data |
| PUT | Replace a resource |
| PATCH | Partially update |
| DELETE | Remove a resource |

## 6.3 HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 301 | Moved Permanently |
| 302 | Temporary Redirect |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 409 | Conflict |
| 422 | Unprocessable Content |
| 429 | Too Many Requests |
| 500 | Internal Server Error |
| 502 | Bad Gateway |
| 503 | Service Unavailable |

Remember:
- 2xx: Success
- 3xx: Redirection
- 4xx: Client error
- 5xx: Server error

## 6.4 HTTP Headers

Headers provide additional request and response information.

Examples:

```http
Content-Type: application/json
Authorization: Bearer token
Accept: application/json
Cache-Control: no-cache
```

## 6.5 Cookies

Cookies are small pieces of data stored by the browser and associated with a website.

Common attributes:
- HttpOnly
- Secure
- SameSite
- Expires
- Max-Age
- Domain
- Path

## 6.6 HTTPS

HTTPS is HTTP protected using TLS.

It provides:
- Encryption
- Data integrity
- Server authentication

## 6.7 DNS

DNS converts domain names into IP addresses.

Example:

`google.com → IP address`

Basic process:
1. Browser checks local cache.
2. Resolver checks its cache.
3. Resolver queries DNS infrastructure.
4. The IP address is returned.
5. Browser connects to the server.

## 6.8 CORS

Cross-Origin Resource Sharing controls whether browsers allow web pages from one origin to access resources from another origin.

An origin consists of:
- Scheme
- Host
- Port

CORS is enforced by browsers, and the server must return appropriate headers.

## 6.9 REST

REST is an architectural style for designing network APIs.

Main ideas:
- Resource-based URLs
- Standard HTTP methods
- Stateless requests
- Representations such as JSON
- Consistent interfaces

## 6.10 Browser Rendering

Simplified process:

1. Parse HTML into the DOM.
2. Parse CSS into the CSSOM.
3. Build the render tree.
4. Calculate layout.
5. Paint elements.
6. Composite layers.

JavaScript can modify the DOM and trigger rendering work.

---

# 7. REACT.JS

## 7.1 What is React?

React is a JavaScript library for building user interfaces.

It uses reusable components and declarative rendering.

## 7.2 Components

Components are reusable pieces of UI.

```jsx
function Welcome() {
    return <h1>Hello World</h1>;
}

export default Welcome;
```

## 7.3 JSX

JSX allows HTML-like syntax inside JavaScript.

```jsx
const name = "John";

function App() {
    return <h1>Hello {name}</h1>;
}
```

JSX is transformed into JavaScript function calls during compilation.

## 7.4 Props

Props pass data from parent components to child components.

```jsx
function User({ name }) {
    return <h1>{name}</h1>;
}

function App() {
    return <User name="John" />;
}
```

Props are read-only from the receiving component's perspective.

## 7.5 State

State stores information that can change over time.

```jsx
import { useState } from "react";

function Counter() {
    const [count, setCount] = useState(0);

    return (
        <button onClick={() => setCount(count + 1)}>
            {count}
        </button>
    );
}
```

Updating state schedules a re-render.

Use functional updates when the next state depends on the previous state:

```jsx
setCount(previous => previous + 1);
```

## 7.6 Conditional Rendering

```jsx
{isLoggedIn ? <Dashboard /> : <Login />}
```

Or:

```jsx
{isLoggedIn && <Dashboard />}
```

## 7.7 Lists and Keys

```jsx
const users = ["John", "Alex"];

function UserList() {
    return (
        <ul>
            {users.map((user, index) => (
                <li key={user}>{user}</li>
            ))}
        </ul>
    );
}
```

Keys help React identify list elements between renders.

Prefer stable unique IDs over array indexes when list items can move, be inserted or deleted.

## 7.8 Event Handling

```jsx
function Button() {
    function handleClick() {
        console.log("Clicked");
    }

    return <button onClick={handleClick}>Click</button>;
}
```

## 7.9 useState

Manages component state.

```jsx
const [name, setName] = useState("");
```

## 7.10 useEffect

Runs synchronization logic with external systems.

```jsx
useEffect(() => {
    console.log("Component mounted");

    return () => {
        console.log("Cleanup");
    };
}, []);
```

Dependency behavior:

- No dependency array: runs after every commit.
- Empty array: runs after initial mount, with development Strict Mode behavior to consider.
- Dependency array: runs when dependencies change.

Use effects for:
- Subscriptions
- Timers
- Browser APIs
- Synchronizing external systems

Avoid using effects unnecessarily for values that can be calculated during rendering.

## 7.11 useContext

Shares data across components without passing props through every level.

```jsx
const ThemeContext = createContext("light");
```

Useful for:
- Theme
- User information
- Locale
- Shared application settings

## 7.12 useRef

Stores a mutable reference that persists between renders without triggering a re-render.

```jsx
const inputRef = useRef(null);

function focusInput() {
    inputRef.current.focus();
}
```

## 7.13 useMemo

Caches a calculated value between renders when dependencies are unchanged.

```jsx
const result = useMemo(() => expensiveCalculation(data), [data]);
```

## 7.14 useCallback

Caches a function reference between renders.

```jsx
const handleClick = useCallback(() => {
    console.log("Clicked");
}, []);
```

Use these performance tools when there is a measured or meaningful reason, not everywhere.

## 7.15 useReducer

Useful when state transitions are more complex.

```jsx
function reducer(state, action) {
    switch (action.type) {
        case "increment":
            return { count: state.count + 1 };

        default:
            return state;
    }
}
```

## 7.16 Custom Hooks

Custom hooks allow logic to be reused across components.

```jsx
function useCounter() {
    const [count, setCount] = useState(0);

    const increment = () => setCount(c => c + 1);

    return { count, increment };
}
```

Custom hook names should start with `use`.

## 7.17 Controlled Components

A controlled input receives its value from React state.

```jsx
function Form() {
    const [name, setName] = useState("");

    return (
        <input
            value={name}
            onChange={event => setName(event.target.value)}
        />
    );
}
```

## 7.18 React Router

React Router enables client-side navigation.

Concepts:
- BrowserRouter
- Routes
- Route
- Link
- useNavigate
- useParams
- Nested routes
- Protected routes

## 7.19 Performance

Important concepts:
- Avoid unnecessary state.
- Keep component responsibilities clear.
- Use stable keys.
- Lazy load large components.
- Split code.
- Avoid unnecessary re-renders.
- Use memoization selectively.
- Virtualize very long lists when appropriate.

## 7.20 Error Boundaries

Error boundaries catch rendering errors in descendant component trees.

They help display fallback UI instead of crashing the entire interface.

They do not catch every error, such as ordinary asynchronous event-handler errors.

## 7.21 Important React Interview Questions

- What is React?
- What is JSX?
- What is the virtual DOM?
- What causes a re-render?
- Props vs state?
- Controlled vs uncontrolled components?
- What is reconciliation?
- What are keys?
- What is useEffect?
- What is the dependency array?
- useMemo vs useCallback?
- useRef vs useState?
- Context API vs Redux?
- What are custom hooks?
- What is prop drilling?
- What are error boundaries?

---

# 8. NEXT.JS

## 8.1 What is Next.js?

Next.js is a React framework that provides routing, rendering strategies, server capabilities and production optimizations.

## 8.2 App Router

Next.js uses a file-system-based routing system.

Example:

```text
app/
    layout.js
    page.js
    about/
        page.js
    users/
        [id]/
            page.js
```

- `page.js`: Route UI.
- `layout.js`: Shared layout.
- `[id]`: Dynamic route segment.

## 8.3 Layouts

Layouts provide shared UI around pages.

```jsx
export default function RootLayout({ children }) {
    return (
        <html lang="en">
            <body>{children}</body>
        </html>
    );
}
```

## 8.4 Server Components

In the App Router, components are Server Components by default.

They:
- Render on the server.
- Can access server-side resources.
- Can fetch data.
- Do not send their component JavaScript to the browser in the same way Client Components do.

## 8.5 Client Components

Use `"use client"` when a component needs client-side capabilities.

Examples:
- State
- Event handlers
- Effects
- Browser APIs
- Client-side interactivity

```jsx
"use client";

import { useState } from "react";

export default function Counter() {
    const [count, setCount] = useState(0);

    return (
        <button onClick={() => setCount(count + 1)}>
            {count}
        </button>
    );
}
```

## 8.6 Server vs Client Components

| Server Component | Client Component |
|---|---|
| Runs on server | Supports browser interactivity |
| Can access server resources | Can use browser APIs |
| No client-side hooks such as useState | Can use React client hooks |
| Good for server-rendered content | Good for interactive UI |

A Server Component can render a Client Component.

## 8.7 Rendering Strategies

### CSR
Client-Side Rendering.

The browser performs much of the rendering.

### SSR
Server-Side Rendering.

The server renders content for a request.

### SSG
Static Site Generation.

Pages are generated ahead of time.

### ISR
Incremental Static Regeneration.

Static content can be regenerated after a configured interval or through on-demand revalidation.

Choose based on data freshness, interactivity, SEO and performance requirements.

## 8.8 Data Fetching

Server-side:

```jsx
export default async function UsersPage() {
    const response = await fetch("https://api.example.com/users");

    const users = await response.json();

    return <pre>{JSON.stringify(users, null, 2)}</pre>;
}
```

Caching behavior depends on the Next.js version and fetch configuration. Do not assume every fetch is cached automatically.

## 8.9 Route Handlers

Used to create API endpoints.

```javascript
export async function GET() {
    return Response.json({ message: "Hello" });
}
```

Example:

```text
app/api/users/route.js
```

## 8.10 Server Actions

Server Actions allow server-side functions to be called from supported React interactions.

```javascript
"use server";

export async function createUser(formData) {
    const name = formData.get("name");

    // Validate and save data securely.
}
```

Validate all input and authorize every sensitive operation on the server.

## 8.11 Loading and Error States

Special files:

```text
loading.js
error.js
not-found.js
```

They help manage loading, failures and missing routes.

## 8.12 Metadata and SEO

```javascript
export const metadata = {
    title: "My Website",
    description: "Website description"
};
```

## 8.13 Caching and Revalidation

Important concepts:
- Request memoization
- Data caching
- Full route caching
- Router caching
- Time-based revalidation
- On-demand revalidation

The exact defaults and APIs can change between Next.js versions.

## 8.14 Middleware

Middleware runs before a request is completed and can handle tasks such as:
- Redirects
- Rewrites
- Request checks
- Lightweight authentication-related routing decisions

It must not replace authorization checks in the actual protected server operation.

## 8.15 Next.js Interview Points

- React vs Next.js
- App Router vs Pages Router
- Server vs Client Components
- SSR vs SSG vs CSR vs ISR
- Server Actions
- Route Handlers
- Dynamic routing
- Caching
- Revalidation
- Metadata
- Hydration
- Streaming
- Suspense

---

# 9. TAILWIND CSS AND UI LIBRARIES

## 9.1 What is Tailwind CSS?

Tailwind is a utility-first CSS framework.

Instead of writing separate CSS rules for every component, we compose utility classes.

```jsx
<button className="bg-blue-600 text-white px-4 py-2 rounded-lg">
    Submit
</button>
```

## 9.2 Common Utilities

Spacing:

```text
p-4
px-4
py-2
m-4
mt-2
gap-4
```

Colors:

```text
bg-blue-500
text-white
border-gray-300
```

Layout:

```text
flex
grid
block
hidden
items-center
justify-between
```

Typography:

```text
text-sm
text-xl
font-bold
text-center
```

## 9.3 Responsive Classes

```jsx
<div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3">
```

The design changes at configured breakpoints.

## 9.4 State Variants

```text
hover:bg-blue-700
focus:ring-2
disabled:opacity-50
dark:bg-gray-900
```

## 9.5 UI Libraries

Examples:
- shadcn/ui
- Material UI
- Radix UI
- Headless UI

A component library provides reusable UI elements and may include accessibility behavior.

shadcn/ui is a collection of components that developers add and customize in their own codebase rather than simply importing one conventional component package.

---

# 10. REDUX TOOLKIT

## 10.1 What is Redux?

Redux is a predictable state management library.

It is useful when multiple components need access to shared application state.

## 10.2 Core Concepts

- Store: Holds application state.
- Action: Describes an event.
- Reducer: Determines the next state.
- Dispatch: Sends an action.
- Selector: Reads state.

## 10.3 Redux Toolkit

Redux Toolkit simplifies Redux development.

Create a slice:

```javascript
import { createSlice } from "@reduxjs/toolkit";

const counterSlice = createSlice({
    name: "counter",

    initialState: {
        value: 0
    },

    reducers: {
        increment: state => {
            state.value += 1;
        },

        decrement: state => {
            state.value -= 1;
        }
    }
});

export const { increment, decrement } = counterSlice.actions;

export default counterSlice.reducer;
```

Redux Toolkit uses Immer to allow mutation-like reducer syntax while producing immutable state updates.

## 10.4 Store

```javascript
import { configureStore } from "@reduxjs/toolkit";
import counterReducer from "./counterSlice";

export const store = configureStore({
    reducer: {
        counter: counterReducer
    }
});
```

## 10.5 Dispatch and Selectors

```jsx
const count = useSelector(state => state.counter.value);

const dispatch = useDispatch();

dispatch(increment());
```

## 10.6 Async Thunks

`createAsyncThunk` handles asynchronous logic such as API requests.

It provides:
- pending
- fulfilled
- rejected

## 10.7 RTK Query

RTK Query handles API fetching and caching.

Features:
- Query endpoints
- Mutation endpoints
- Automatic cache management
- Loading states
- Error states
- Cache invalidation

## 10.8 Redux vs Context API

Context:
- Shares values through a component tree.
- Suitable for relatively simple shared state.

Redux:
- Centralized state management.
- Predictable update patterns.
- Useful for complex shared application state.
- Better tooling for debugging and tracking updates.

Not every application needs Redux.

---

# 11. NODE.JS

## 11.1 What is Node.js?

Node.js is a JavaScript runtime that executes JavaScript outside the browser.

It is commonly used for backend applications and APIs.

## 11.2 Architecture

Important components:
- V8 engine
- Event loop
- JavaScript call stack
- Runtime APIs
- Thread pool for certain operations
- Event-driven architecture

Node.js is particularly useful for I/O-heavy applications.

## 11.3 Modules

CommonJS:

```javascript
const fs = require("fs");

module.exports = {};
```

ES Modules:

```javascript
import fs from "node:fs";

export default {};
```

## 11.4 npm

npm manages packages and project dependencies.

```bash
npm init -y
npm install express
npm install -D nodemon
npm uninstall express
```

Important files:
- package.json
- package-lock.json
- node_modules

## 11.5 File System

```javascript
import fs from "node:fs/promises";

const data = await fs.readFile("data.txt", "utf8");

await fs.writeFile("output.txt", data);
```

## 11.6 Events

Node.js uses event-driven programming.

```javascript
import EventEmitter from "node:events";

const emitter = new EventEmitter();

emitter.on("message", data => {
    console.log(data);
});

emitter.emit("message", "Hello");
```

## 11.7 Streams

Streams process data piece by piece.

Types:
- Readable
- Writable
- Duplex
- Transform

Useful for:
- Large files
- Network communication
- Data processing

## 11.8 Buffers

Buffers represent binary data.

Useful for:
- Files
- Images
- Network packets
- Streams

## 11.9 Environment Variables

```javascript
const port = process.env.PORT || 3000;
```

Use environment variables for configuration and secrets.

Never commit secret values to GitHub.

---

# 12. EXPRESS.JS

## 12.1 What is Express?

Express is a minimal web framework for Node.js.

It simplifies:
- Routing
- Middleware
- Request handling
- Response handling
- API development

## 12.2 Basic Server

```javascript
const express = require("express");

const app = express();

app.use(express.json());

app.get("/", (req, res) => {
    res.send("Hello World");
});

app.listen(3000, () => {
    console.log("Server running");
});
```

## 12.3 Routing

```javascript
app.get("/users", handler);
app.post("/users", handler);
app.put("/users/:id", handler);
app.patch("/users/:id", handler);
app.delete("/users/:id", handler);
```

## 12.4 Request Parameters

Route parameters:

```javascript
app.get("/users/:id", (req, res) => {
    console.log(req.params.id);
});
```

Query parameters:

```text
/users?page=1&limit=10
```

```javascript
req.query.page
```

Request body:

```javascript
req.body
```

## 12.5 Middleware

Middleware functions run during the request-response lifecycle.

```javascript
function logger(req, res, next) {
    console.log(req.method, req.url);
    next();
}

app.use(logger);
```

Middleware can:
- Execute code
- Modify request or response objects
- End a request
- Pass control to the next middleware

If middleware neither ends the response nor calls `next()`, the request may hang.

## 12.6 Controllers

Controllers separate request-handling logic from route definitions.

Example structure:

```text
src/
    controllers/
    routes/
    models/
    middleware/
    services/
    config/
    app.js
    server.js
```

## 12.7 Error Handling

Centralized error middleware:

```javascript
function errorHandler(err, req, res, next) {
    console.error(err);

    res.status(err.statusCode || 500).json({
        message: err.message || "Internal Server Error"
    });
}
```

Register it after routes.

Async errors should be passed to the error handler. Modern Express versions support rejected async route handlers differently from older versions, so check the version being used.

## 12.8 Validation

Validate:
- Required fields
- Data types
- String length
- Email format
- Numeric ranges
- Allowed values

Libraries:
- Zod
- Joi
- express-validator

## 12.9 Authentication Middleware

Typical flow:

1. Read authentication credentials.
2. Verify the token or session.
3. Identify the user.
4. Attach user information to the request.
5. Continue to the protected route.

## 12.10 API Security

Important middleware and practices:
- Helmet
- Rate limiting
- CORS configuration
- Input validation
- Secure cookies
- Password hashing
- Authorization checks

---

# 13. FLASK AND FASTAPI

## 13.1 Flask

Flask is a lightweight Python web framework.

Basic application:

```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Hello World"})

if __name__ == "__main__":
    app.run(debug=True)
```

## 13.2 Flask Concepts

- Application instance
- Routes
- Request object
- Response object
- Blueprints
- Configuration
- Templates
- Error handlers
- Extensions
- Database integration

Blueprints help organize larger Flask applications into modules.

## 13.3 FastAPI

FastAPI is a modern Python framework for building APIs.

It uses Python type hints and Pydantic for validation.

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}
```

## 13.4 Path and Query Parameters

```python
@app.get("/users/{user_id}")
def get_user(user_id: int, active: bool = True):
    return {
        "user_id": user_id,
        "active": active
    }
```

## 13.5 Pydantic Models

```python
from pydantic import BaseModel, EmailStr

class User(BaseModel):
    name: str
    email: EmailStr
    age: int
```

Use models to validate request data and define data structures.

## 13.6 Dependency Injection

FastAPI provides dependencies through `Depends()`.

```python
from fastapi import Depends

def get_database():
    return "database connection"

@app.get("/users")
def users(db = Depends(get_database)):
    return {"database": db}
```

Dependencies are useful for:
- Authentication
- Database sessions
- Shared validation
- Reusable services

## 13.7 Async Endpoints

```python
@app.get("/data")
async def get_data():
    return {"message": "Async endpoint"}
```

Use async for suitable I/O-bound operations. Blocking code inside an async endpoint can still block the event loop.

## 13.8 Flask vs FastAPI

| Flask | FastAPI |
|---|---|
| Lightweight framework | API-focused modern framework |
| Flexible | Type-hint driven |
| Validation often added separately | Pydantic validation integrated |
| Extensions provide many capabilities | Automatic API documentation |
| Supports async capabilities in modern versions | Strong async support |

---

# 14. REST API DEVELOPMENT

## 14.1 What is an API?

API stands for Application Programming Interface.

It allows different software systems to communicate through defined interfaces.

Example:

A frontend sends a request to a backend API to retrieve user information.

## 14.2 CRUD

CRUD represents the four common data operations.

| Operation | HTTP Method | Example |
|---|---|---|
| Create | POST | Create user |
| Read | GET | Fetch user |
| Update | PUT/PATCH | Update user |
| Delete | DELETE | Delete user |

## 14.3 Request Lifecycle

1. Client sends a request.
2. Server receives it.
3. Middleware executes.
4. Route matches.
5. Authentication and authorization run.
6. Input is validated.
7. Controller or service executes.
8. Database operation occurs.
9. Server returns a response.

## 14.4 API Design

Use resource-based URLs:

```text
GET    /api/users
GET    /api/users/123
POST   /api/users
PATCH  /api/users/123
DELETE /api/users/123
```

Avoid using action names unnecessarily in resource URLs.

## 14.5 Pagination

Offset-based example:

```text
GET /api/users?page=2&limit=10
```

Cursor-based pagination uses a cursor representing a position in the result set.

Cursor pagination is often preferable for large or frequently changing datasets.

## 14.6 Filtering and Sorting

```text
GET /api/products?category=books
GET /api/products?sort=price
GET /api/products?minPrice=100
```

Validate allowed fields and sort directions.

## 14.7 Idempotency

An operation is idempotent if repeating it produces the same intended effect as performing it once.

GET, PUT and DELETE are defined as idempotent HTTP methods.

POST is generally not idempotent, although an API can implement idempotency keys for safe retries.

## 14.8 API Versioning

Example:

```text
/api/v1/users
/api/v2/users
```

Versioning helps evolve APIs while managing compatibility.

## 14.9 API Documentation

OpenAPI describes HTTP APIs in a standardized format.

Tools:
- Swagger UI
- Postman
- FastAPI automatic documentation

---

# 15. GRAPHQL

## 15.1 What is GraphQL?

GraphQL is a query language and runtime for APIs.

It allows clients to request the specific data they need.

## 15.2 REST vs GraphQL

| REST | GraphQL |
|---|---|
| Multiple resource endpoints | Commonly one endpoint |
| Server defines response shape | Client selects response fields |
| May require multiple requests | Can fetch related data in one query |
| HTTP methods describe operations | Queries and mutations describe operations |

GraphQL is not automatically faster than REST. Schema design and resolver performance matter.

## 15.3 Schema

A schema defines available types and operations.

```graphql
type User {
    id: ID!
    name: String!
    email: String!
}
```

`!` means the field is non-null.

## 15.4 Query

```graphql
query {
    users {
        id
        name
    }
}
```

## 15.5 Mutation

Mutations modify data.

```graphql
mutation {
    createUser(name: "John") {
        id
        name
    }
}
```

## 15.6 Resolvers

Resolvers contain the logic used to fetch or modify data.

```javascript
const resolvers = {
    Query: {
        users: () => {
            return users;
        }
    }
};
```

## 15.7 Important Concepts

- Schema
- Types
- Queries
- Mutations
- Subscriptions
- Resolvers
- Arguments
- Input types
- Scalars
- Enums
- Interfaces
- Unions
- Pagination
- Authentication
- Authorization

## 15.8 N+1 Problem

The N+1 problem happens when fetching a list and then making an additional query for each item's related data.

Solutions:
- DataLoader
- Batching
- Eager loading
- Optimized database queries

---

# 16. SOCKET.IO AND REAL-TIME SYSTEMS

## 16.1 What are WebSockets?

WebSockets provide a persistent, bidirectional communication channel between client and server.

Unlike ordinary HTTP request-response communication, either side can send messages through an established connection.

## 16.2 Socket.IO

Socket.IO is a library that provides real-time event-based communication.

It commonly uses WebSockets when available and can fall back to other transports.

## 16.3 Basic Server

```javascript
const { Server } = require("socket.io");

const io = new Server(3000, {
    cors: {
        origin: "http://localhost:3001"
    }
});

io.on("connection", socket => {
    console.log("User connected");

    socket.on("message", data => {
        io.emit("message", data);
    });

    socket.on("disconnect", () => {
        console.log("User disconnected");
    });
});
```

## 16.4 Basic Client

```javascript
import { io } from "socket.io-client";

const socket = io("http://localhost:3000");

socket.on("connect", () => {
    console.log(socket.id);
});

socket.emit("message", "Hello");

socket.on("message", data => {
    console.log(data);
});
```

## 16.5 Rooms

Rooms allow sockets to join specific groups.

```javascript
socket.join("room1");

io.to("room1").emit("message", "Hello room");
```

## 16.6 Namespaces

Namespaces separate logical communication channels.

## 16.7 Broadcasting

- `io.emit()`: Sends to all connected clients.
- `socket.emit()`: Sends to one socket.
- `socket.broadcast.emit()`: Sends to everyone except the sender.
- `io.to(room).emit()`: Sends to a room.

## 16.8 Real-Time Use Cases

- Chat applications
- Live notifications
- Collaborative editing
- Multiplayer applications
- Live dashboards
- Trading alerts

## 16.9 Important Considerations

- Authenticate connections.
- Authorize room membership.
- Validate events.
- Handle disconnects.
- Handle reconnection.
- Avoid trusting client-supplied user identities.
- Use a shared adapter when scaling across multiple server instances.

---

# 17. SQL AND POSTGRESQL

## 17.1 What is SQL?

SQL stands for Structured Query Language.

It is used to manage relational databases.

## 17.2 Relational Database

Data is stored in tables.

A table contains:
- Rows: Records
- Columns: Attributes
- Primary keys: Unique identifiers
- Foreign keys: References to other tables

## 17.3 Database Commands

Categories:

- DDL: CREATE, ALTER, DROP
- DML: INSERT, UPDATE, DELETE
- DQL: SELECT
- DCL: GRANT, REVOKE
- TCL: COMMIT, ROLLBACK

## 17.4 Create Table

```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE,
    age INTEGER
);
```

## 17.5 Insert

```sql
INSERT INTO users (name, email, age)
VALUES ('John', 'john@example.com', 25);
```

## 17.6 Select

```sql
SELECT * FROM users;

SELECT name, email
FROM users
WHERE age > 18;
```

## 17.7 Update

```sql
UPDATE users
SET age = 26
WHERE id = 1;
```

## 17.8 Delete

```sql
DELETE FROM users
WHERE id = 1;
```

Always be careful with UPDATE and DELETE without WHERE conditions.

## 17.9 Filtering

```sql
WHERE
AND
OR
NOT
IN
BETWEEN
LIKE
ILIKE
IS NULL
```

Example:

```sql
SELECT *
FROM users
WHERE age BETWEEN 18 AND 30;
```

## 17.10 Sorting and Limiting

```sql
SELECT *
FROM users
ORDER BY age DESC
LIMIT 10 OFFSET 20;
```

## 17.11 Aggregate Functions

```sql
COUNT()
SUM()
AVG()
MIN()
MAX()
```

Example:

```sql
SELECT COUNT(*)
FROM users;
```

## 17.12 GROUP BY and HAVING

```sql
SELECT department, COUNT(*)
FROM employees
GROUP BY department
HAVING COUNT(*) > 5;
```

- WHERE filters rows before grouping.
- HAVING filters groups after grouping.

## 17.13 Joins

INNER JOIN: Returns matching rows.

LEFT JOIN: Returns all left rows and matching right rows.

RIGHT JOIN: Returns all right rows and matching left rows.

FULL OUTER JOIN: Returns all rows from both sides, matching where possible.

```sql
SELECT users.name, orders.amount
FROM users
INNER JOIN orders
ON users.id = orders.user_id;
```

## 17.14 Subqueries

A query inside another query.

```sql
SELECT *
FROM users
WHERE id IN (
    SELECT user_id
    FROM orders
);
```

## 17.15 Primary and Foreign Keys

Primary key:
- Uniquely identifies a record.
- Cannot be NULL.

Foreign key:
- References a key in another table.
- Helps maintain referential integrity.

## 17.16 Constraints

- PRIMARY KEY
- FOREIGN KEY
- UNIQUE
- NOT NULL
- CHECK
- DEFAULT

## 17.17 Normalization

Normalization organizes relational data to reduce duplication and update anomalies.

### 1NF
Values should be atomic, with no repeating groups.

### 2NF
Must satisfy 1NF and remove partial dependencies on part of a candidate key.

### 3NF
Must satisfy 2NF and remove transitive dependencies of non-key attributes on candidate keys.

Normalization improves data consistency, but some systems intentionally denormalize for performance.

## 17.18 Indexes

Indexes speed up data retrieval.

```sql
CREATE INDEX idx_users_email
ON users(email);
```

Advantages:
- Faster lookups
- Better query performance

Disadvantages:
- Additional storage
- Slower writes and updates
- Maintenance overhead

## 17.19 Transactions

A transaction is a group of database operations treated as one logical unit.

```sql
BEGIN;

UPDATE accounts
SET balance = balance - 100
WHERE id = 1;

UPDATE accounts
SET balance = balance + 100
WHERE id = 2;

COMMIT;
```

Use `ROLLBACK` to undo an uncommitted transaction.

## 17.20 ACID

- Atomicity: All or nothing.
- Consistency: Valid database state is maintained.
- Isolation: Concurrent transactions are controlled.
- Durability: Committed changes persist.

## 17.21 PostgreSQL

PostgreSQL is an open-source relational database.

Important features:
- SQL support
- Transactions
- Indexes
- JSONB
- Foreign keys
- Constraints
- Views
- Window functions
- Common table expressions
- Advanced query capabilities

## 17.22 Query Optimization

Important techniques:
- Add indexes based on query patterns.
- Avoid fetching unnecessary columns.
- Use pagination.
- Avoid N+1 queries.
- Analyze execution plans.
- Use `EXPLAIN` and `EXPLAIN ANALYZE`.
- Keep database statistics updated.

---

# 18. MONGODB AND MONGOOSE

## 18.1 What is MongoDB?

MongoDB is a document-oriented NoSQL database.

It stores data in documents rather than traditional relational rows.

Example:

```json
{
    "name": "John",
    "age": 25,
    "skills": ["Python", "JavaScript"]
}
```

## 18.2 Concepts

- Database
- Collection
- Document
- Field
- ObjectId
- BSON

## 18.3 CRUD

Insert:

```javascript
db.users.insertOne({
    name: "John",
    age: 25
});
```

Read:

```javascript
db.users.find({
    age: { $gt: 18 }
});
```

Update:

```javascript
db.users.updateOne(
    { name: "John" },
    { $set: { age: 26 } }
);
```

Delete:

```javascript
db.users.deleteOne({
    name: "John"
});
```

## 18.4 Query Operators

Comparison:

```text
$eq
$ne
$gt
$gte
$lt
$lte
$in
$nin
```

Logical:

```text
$and
$or
$not
$nor
```

Array:

```text
$all
$elemMatch
$size
```

## 18.5 Projection

Projection selects specific fields.

```javascript
db.users.find(
    {},
    { name: 1, email: 1 }
);
```

## 18.6 Aggregation Pipeline

Aggregation processes documents through stages.

Common stages:

- `$match`
- `$project`
- `$group`
- `$sort`
- `$limit`
- `$skip`
- `$unwind`
- `$lookup`

Example:

```javascript
db.orders.aggregate([
    {
        $group: {
            _id: "$userId",
            total: { $sum: "$amount" }
        }
    }
]);
```

## 18.7 Indexes

Indexes improve query performance.

```javascript
db.users.createIndex({ email: 1 });
```

## 18.8 Embedding vs Referencing

Embedding:
- Store related data inside one document.
- Good for data frequently accessed together.
- Can reduce joins.

Referencing:
- Store IDs connecting documents.
- Useful for independently managed or large related datasets.

## 18.9 Mongoose

Mongoose is an ODM for MongoDB and Node.js.

Schema:

```javascript
const mongoose = require("mongoose");

const userSchema = new mongoose.Schema({
    name: {
        type: String,
        required: true
    },

    email: {
        type: String,
        required: true,
        unique: true
    },

    age: Number
});
```

Model:

```javascript
const User = mongoose.model("User", userSchema);
```

CRUD:

```javascript
const user = await User.create({
    name: "John",
    email: "john@example.com"
});

const users = await User.find();

await User.findByIdAndUpdate(id, {
    age: 26
});

await User.findByIdAndDelete(id);
```

## 18.10 Population

Population replaces referenced IDs with related document data.

```javascript
const user = await User.findById(id)
    .populate("orders");
```

Use population thoughtfully because it can create performance problems if overused.

---

# 19. PRISMA ORM

## 19.1 What is an ORM?

ORM stands for Object-Relational Mapping.

It allows developers to interact with relational databases using programming-language objects and methods.

Prisma is a modern ORM for Node.js and TypeScript/JavaScript applications.

## 19.2 Schema

```prisma
model User {
    id    Int    @id @default(autoincrement())
    name  String
    email String @unique

    posts Post[]
}

model Post {
    id       Int    @id @default(autoincrement())
    title    String
    authorId Int

    author User @relation(fields: [authorId], references: [id])
}
```

## 19.3 Migrations

Migrations apply schema changes to the database.

```bash
npx prisma migrate dev --name init
```

## 19.4 Prisma Client

```javascript
const users = await prisma.user.findMany();
```

Create:

```javascript
const user = await prisma.user.create({
    data: {
        name: "John",
        email: "john@example.com"
    }
});
```

Update:

```javascript
await prisma.user.update({
    where: { id: 1 },
    data: { name: "Alex" }
});
```

Delete:

```javascript
await prisma.user.delete({
    where: { id: 1 }
});
```

## 19.5 Relations

Common relationships:

- One-to-one
- One-to-many
- Many-to-many

## 19.6 Transactions

Transactions group operations into one logical unit.

Prisma supports transaction APIs for executing multiple operations safely.

## 19.7 Important Prisma Concepts

- Schema
- Models
- Fields
- Relations
- Migrations
- Prisma Client
- Filtering
- Sorting
- Pagination
- Nested writes
- Transactions
- Connection management

---

# 20. REDIS

## 20.1 What is Redis?

Redis is an in-memory data store commonly used for caching, messaging and fast data access.

## 20.2 Data Types

- Strings
- Lists
- Sets
- Sorted sets
- Hashes
- Streams

## 20.3 Basic Commands

```text
SET name John
GET name
DEL name
EXISTS name
EXPIRE name 60
TTL name
```

## 20.4 Caching

Caching stores frequently accessed data to reduce repeated expensive operations.

Example:

1. Client requests product data.
2. Application checks Redis.
3. If found, return cached data.
4. If not found, fetch from database.
5. Store the result in Redis.
6. Return the result.

## 20.5 Cache-Aside Pattern

The application controls cache lookup and updates.

Important considerations:
- Cache expiration
- Cache invalidation
- Stale data
- Cache stampede
- Cache key design

## 20.6 Pub/Sub

Redis Pub/Sub allows publishers to send messages to subscribers.

Useful for simple messaging and event notifications.

Messages are not automatically persisted for offline subscribers.

## 20.7 Redis Use Cases

- API caching
- Session storage
- Rate limiting
- Leaderboards
- Real-time counters
- Pub/Sub
- Distributed coordination

---

# 21. AUTHENTICATION

## 21.1 Authentication vs Authorization

Authentication answers:

**Who are you?**

Authorization answers:

**What are you allowed to do?**

Example:
- Logging in verifies identity.
- Checking whether the user is an admin verifies permission.

## 21.2 Password Hashing

Passwords should not be stored as plain text.

Use a password hashing algorithm such as:
- Argon2id
- bcrypt
- scrypt

Hashing is one-way; encryption is designed to be reversible with the appropriate key.

## 21.3 Sessions

Session-based authentication:

1. User submits credentials.
2. Server verifies them.
3. Server creates a session.
4. Session ID is sent in a cookie.
5. Browser sends the cookie with future requests.
6. Server validates the session.

## 21.4 JWT

JWT stands for JSON Web Token.

A JWT commonly contains three parts:

```text
Header.Payload.Signature
```

Header:
- Token type
- Signing algorithm

Payload:
- Claims and data

Signature:
- Verifies token integrity and authenticity.

JWT is usually signed, not encrypted. Do not put sensitive information in its payload.

## 21.5 Access and Refresh Tokens

Access token:
- Used to access protected resources.
- Usually short-lived.

Refresh token:
- Used to obtain new access tokens.
- Must be stored and protected carefully.
- Can be rotated and revoked.

## 21.6 OAuth 2.0

OAuth 2.0 is an authorization framework.

It allows an application to obtain limited access to resources without receiving the user's password.

Common flow: Authorization Code with PKCE.

High-level process:

1. User selects a provider.
2. Application redirects to the provider.
3. User authenticates and grants permission.
4. Provider redirects with an authorization code.
5. Application exchanges the code for tokens.
6. Application uses the token according to its granted permissions.

OpenID Connect adds an identity layer on top of OAuth 2.0.

## 21.7 Google Authentication

Typical process:
- Register application in Google Cloud.
- Configure OAuth consent and credentials.
- Set redirect URI.
- Use a supported authentication library.
- Verify the returned identity token on the server.
- Create or retrieve the application user.
- Establish a secure application session.

Never trust unverified client-provided identity data.

## 21.8 Role-Based Access Control

Example roles:

- Admin
- Manager
- User

Example permissions:

| Role | View Users | Create Users | Delete Users |
|---|---|---|---|
| Admin | Yes | Yes | Yes |
| Manager | Yes | Yes | No |
| User | Limited | No | No |

Always enforce authorization on the server.

## 21.9 Supabase Auth

Supabase provides authentication services integrated with its platform.

Features:
- Email and password
- Magic links
- OAuth providers
- Sessions
- JWT-based access
- User management
- Row Level Security integration

Important: Supabase Row Level Security policies must be configured correctly. Hiding UI controls is not security.

---

# 22. WEB SECURITY

## 22.1 SQL Injection

Occurs when untrusted input changes the structure of a SQL query.

Prevention:
- Parameterized queries
- Prepared statements
- ORM query APIs
- Input validation
- Least-privilege database accounts

## 22.2 XSS

Cross-Site Scripting happens when malicious scripts execute in another user's browser.

Types:
- Stored XSS
- Reflected XSS
- DOM-based XSS

Prevention:
- Context-aware output encoding
- Safe rendering APIs
- Sanitization when HTML must be accepted
- Content Security Policy
- Avoid unsafe HTML insertion

## 22.3 CSRF

Cross-Site Request Forgery tricks an authenticated browser into making an unwanted request.

Prevention:
- CSRF tokens
- SameSite cookies
- Origin and Referer checks where appropriate
- Proper request design

## 22.4 CORS

Configure allowed origins carefully.

Avoid allowing every origin with credentials.

## 22.5 Password Security

- Hash passwords.
- Never store plain-text passwords.
- Use strong password hashing.
- Add login rate limits.
- Support secure password reset.
- Protect authentication tokens.

## 22.6 Secure Cookies

Important attributes:

```text
HttpOnly
Secure
SameSite
```

## 22.7 OWASP Top 10

Understand common application security risks, including:
- Broken access control
- Cryptographic failures
- Injection
- Insecure design
- Security misconfiguration
- Vulnerable components
- Authentication failures
- Software and data integrity failures
- Logging and monitoring failures
- Mishandling exceptional conditions

---

# 23. GIT AND GITHUB

## 23.1 What is Git?

Git is a distributed version control system.

It tracks changes in files and allows developers to collaborate.

GitHub is a platform for hosting Git repositories and collaborating.

## 23.2 Basic Commands

```bash
git init
git clone <repository-url>
git status
git add .
git commit -m "Initial commit"
git push
git pull
```

## 23.3 Branching

```bash
git branch
git branch feature-login
git switch feature-login
git switch -c feature-dashboard
```

## 23.4 Merging

```bash
git switch main
git merge feature-login
```

Merging combines changes from one branch into another.

## 23.5 Rebasing

```bash
git rebase main
```

Rebase moves or reapplies commits on top of another base.

Avoid rewriting shared history without coordination.

## 23.6 Merge Conflicts

Conflicts occur when Git cannot automatically combine changes.

Resolution:
1. Open conflicted files.
2. Understand both changes.
3. Edit the file to the intended final version.
4. Remove conflict markers.
5. Stage the resolved files.
6. Complete the merge or rebase.

## 23.7 Pull Requests

A pull request proposes changes for review and merging.

Benefits:
- Code review
- Discussion
- Automated checks
- Collaboration

## 23.8 Other Important Concepts

- `.gitignore`
- HEAD
- Working directory
- Staging area
- Repository
- Commit history
- Tags
- Cherry-pick
- Revert
- Reset
- Stash
- Fork
- Upstream remote

## 23.9 Git Workflows

Common approaches:
- Feature branches
- GitHub Flow
- Git Flow

For many smaller teams, short-lived feature branches and pull requests are sufficient.

---

# 24. DOCKER

## 24.1 What is Docker?

Docker is a platform for packaging and running applications in containers.

A container includes the application and its required runtime dependencies.

## 24.2 Container vs Virtual Machine

| Container | Virtual Machine |
|---|---|
| Shares host kernel | Runs a guest OS |
| Usually lightweight | Usually heavier |
| Starts quickly | Often slower to start |
| Process isolation | Hardware-level virtualization |

## 24.3 Image vs Container

Image:
- Read-only packaged application template.

Container:
- Running instance of an image.

## 24.4 Dockerfile

```dockerfile
FROM node:22-alpine

WORKDIR /app

COPY package*.json ./

RUN npm install

COPY . .

EXPOSE 3000

CMD ["npm", "start"]
```

## 24.5 Build and Run

```bash
docker build -t my-app .

docker run -p 3000:3000 my-app
```

## 24.6 Important Commands

```bash
docker images
docker ps
docker ps -a
docker run
docker stop
docker start
docker rm
docker rmi
docker logs
docker exec
```

## 24.7 Volumes

Volumes persist data beyond the lifetime of a container.

Useful for:
- Database storage
- Development file synchronization
- Persistent application data

## 24.8 Networks

Docker networks allow containers to communicate.

For example, an API container can connect to a PostgreSQL container through a shared Docker network.

## 24.9 Docker Compose

Compose manages multiple services.

```yaml
services:
  app:
    build: .
    ports:
      - "3000:3000"
    depends_on:
      - db

  db:
    image: postgres:17
    environment:
      POSTGRES_USER: app
      POSTGRES_PASSWORD: example
      POSTGRES_DB: mydb
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

Use secrets or environment configuration appropriate for the environment. Do not commit real production credentials.

---

# 25. GITHUB ACTIONS AND CI/CD

## 25.1 What is CI/CD?

CI means Continuous Integration.

CD can mean Continuous Delivery or Continuous Deployment.

CI/CD automates software testing, building and releasing.

## 25.2 Workflow

GitHub Actions workflows are defined in:

```text
.github/workflows/
```

## 25.3 Basic Workflow

```yaml
name: Node CI

on:
  push:
    branches: [main]

  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout code
        uses: actions/checkout@v4

      - name: Setup Node
        uses: actions/setup-node@v4
        with:
          node-version: 22

      - name: Install dependencies
        run: npm ci

      - name: Run tests
        run: npm test
```

## 25.4 Important Concepts

- Workflow
- Event
- Job
- Step
- Runner
- Action
- Artifact
- Cache
- Environment
- Secrets
- Matrix strategy

## 25.5 CI Pipeline

Typical process:

1. Developer pushes code.
2. GitHub Actions starts workflow.
3. Dependencies are installed.
4. Tests run.
5. Build runs.
6. Results are reported.

## 25.6 CD Pipeline

Typical process:

1. Code passes CI.
2. Application is built.
3. Deployment credentials are accessed securely.
4. Application is deployed.
5. Health checks verify the deployment.

---

# 26. DEPLOYMENT AND PRODUCTION

## 26.1 What is Deployment?

Deployment makes an application available in an environment where users can access it.

## 26.2 Frontend Hosting

Examples:
- Vercel
- Netlify
- Cloudflare Pages

## 26.3 Backend Hosting

Examples:
- Render
- Railway
- Fly.io
- Cloud providers

The exact service should be selected based on reliability, pricing, region, scaling and operational requirements.

## 26.4 Database Hosting

Examples:
- Supabase
- Neon
- Managed PostgreSQL providers
- MongoDB Atlas

## 26.5 Environment Variables

Development:

```env
DATABASE_URL=...
JWT_SECRET=...
API_KEY=...
```

Access in Node:

```javascript
process.env.DATABASE_URL
```

Never commit real secrets to a public repository.

## 26.6 Production vs Development

Development:
- Debugging
- Hot reload
- Detailed error messages
- Local resources

Production:
- Optimized builds
- Secure configuration
- Monitoring
- Logging
- Backups
- Performance controls

## 26.7 DNS and Domains

DNS maps domain names to infrastructure.

Common records:
- A
- AAAA
- CNAME
- MX
- TXT
- NS

## 26.8 HTTPS and SSL/TLS

HTTPS protects communication between the client and server.

Production applications should use valid TLS certificates.

## 26.9 Logging and Monitoring

Monitor:
- Application errors
- Request latency
- Server health
- Database performance
- CPU and memory
- Traffic
- Availability

Tools include:
- Cloud provider monitoring
- Sentry
- OpenTelemetry
- Prometheus
- Grafana

---

# 27. AI AND LLM FUNDAMENTALS

## 27.1 AI vs ML vs Deep Learning

AI:
- Broad field of making machines perform intelligent tasks.

Machine Learning:
- Systems learn patterns from data.

Deep Learning:
- Machine learning using multi-layer neural networks.

LLMs:
- Large language models trained to process and generate language.

## 27.2 What is an LLM?

An LLM is a model trained on large amounts of text and other data to understand and generate language.

Examples include GPT, Claude and Gemini model families.

## 27.3 Tokens

Models process text as tokens.

A token can represent:
- A word
- Part of a word
- Punctuation
- Other text units

Input and output usage is commonly measured in tokens.

## 27.4 Context Window

The context window is the amount of information a model can consider in a single interaction.

It may include:
- System instructions
- Conversation history
- User input
- Tool outputs
- Model responses

## 27.5 Temperature

Temperature influences the randomness of generated responses.

- Lower temperature: Often more consistent.
- Higher temperature: Often more varied.

It does not guarantee correctness or creativity.

## 27.6 Prompt Engineering

A good prompt specifies:

- Role or task
- Context
- Instructions
- Constraints
- Expected output
- Examples, when useful

Example:

```text
You are a technical assistant.

Explain the following Python concept:
Topic: Decorators

Requirements:
- Use simple language.
- Include one code example.
- Explain the execution flow.
- Mention common interview questions.
```

## 27.7 Structured Outputs

Structured outputs make models return data in a defined format, such as JSON matching a schema.

Useful for:
- Data extraction
- API workflows
- Classification
- Form generation
- Automation

Always validate model output before trusting it.

## 27.8 Function Calling

Function calling allows a model to request execution of predefined application functions.

Example:
- User asks for weather.
- Model requests a weather tool.
- Application executes the tool.
- Tool returns results.
- Model explains the result.

The model does not automatically execute arbitrary code. The application controls tool execution and permissions.

## 27.9 Streaming

Streaming returns model output progressively rather than waiting for the entire response.

Useful for:
- Chat applications
- Live assistants
- Better perceived responsiveness

## 27.10 Hallucinations

A hallucination occurs when a model generates unsupported or incorrect information.

Reduce risk through:
- Retrieval from reliable sources
- Validation
- Structured outputs
- Tool verification
- Clear instructions
- Human review for high-impact actions

---

# 28. AI APPLICATION DEVELOPMENT

## 28.1 OpenAI API

The OpenAI API allows applications to interact with supported OpenAI models.

Typical workflow:

1. Obtain API credentials.
2. Install the official SDK.
3. Send a request.
4. Receive the model response.
5. Process or display the result.

Example using JavaScript:

```javascript
import OpenAI from "openai";

const client = new OpenAI({
    apiKey: process.env.OPENAI_API_KEY
});

const response = await client.responses.create({
    model: "YOUR_SUPPORTED_MODEL",
    input: "Explain REST APIs simply."
});

console.log(response.output_text);
```

Use a model supported by your API account and current API documentation.

## 28.2 Chat Interface

A typical AI chat application includes:

- Message input
- Conversation history
- User and assistant messages
- Loading states
- Streaming
- Error handling
- Conversation storage
- Authentication

## 28.3 Conversation History

The application may store messages in a database and send relevant history to the model.

Important:
- Token limits
- Context selection
- Conversation summarization
- Data privacy
- Retention policies

## 28.4 Embeddings

Embeddings are numerical representations of data.

They help represent semantic meaning.

Similar content can have nearby embedding vectors according to a chosen similarity metric.

Uses:
- Semantic search
- Recommendation systems
- Retrieval
- Clustering

## 28.5 Vector Databases

Vector databases store and search vector representations.

Examples:
- Pinecone
- Weaviate
- Qdrant
- Chroma
- pgvector in PostgreSQL

Common operations:
- Insert vectors
- Search by similarity
- Filter by metadata
- Update and delete records

## 28.6 RAG

RAG stands for Retrieval-Augmented Generation.

It combines information retrieval with language generation.

Typical flow:

1. Collect documents.
2. Extract text.
3. Split documents into chunks.
4. Generate embeddings.
5. Store embeddings in a vector database.
6. Receive a user question.
7. Generate a query embedding.
8. Retrieve relevant chunks.
9. Send the question and context to the LLM.
10. Generate an answer.

## 28.7 Chunking

Chunking divides large documents into smaller pieces.

Important parameters:
- Chunk size
- Overlap
- Semantic boundaries
- Metadata
- Document structure

Poor chunking can reduce retrieval quality.

## 28.8 Retrieval

Retrieval identifies relevant information.

Methods:
- Vector similarity search
- Keyword search
- Hybrid search
- Metadata filtering
- Reranking

## 28.9 Evaluation

Evaluate AI systems for:
- Relevance
- Accuracy
- Retrieval quality
- Faithfulness to sources
- Latency
- Cost
- Safety

---

# 29. AI AGENTS

## 29.1 What is an AI Agent?

An AI agent is a system that uses a model to decide how to perform tasks, often by selecting tools and executing multiple steps.

A basic AI application generates responses.

An agent can also interact with external systems through tools.

## 29.2 Agent Architecture

Typical components:

- LLM
- Instructions
- Tools
- State
- Memory
- Planning
- Execution
- Evaluation

## 29.3 Tool Calling

Example tools:

- Search database
- Send email
- Retrieve document
- Create calendar event
- Query an API

The application must validate tool inputs and enforce permissions.

## 29.4 Agent Workflow

1. Receive user request.
2. Understand the task.
3. Decide whether a tool is needed.
4. Request tool execution.
5. Receive tool output.
6. Continue reasoning or complete the response.
7. Return the result.

## 29.5 Memory

Types:

- Short-term memory: Current interaction state.
- Long-term memory: Information stored across interactions.
- Episodic memory: Records of past events.
- Semantic memory: Generalized facts.

Memory should be controlled, relevant and privacy-aware.

## 29.6 Human-in-the-Loop

Some actions should require human approval.

Examples:
- Sending emails
- Making purchases
- Deleting data
- Financial transactions
- Changing account permissions

## 29.7 Multi-Agent Systems

Multiple specialized agents may work together.

Example:
- Research agent
- Data analysis agent
- Writing agent
- Review agent

Multi-agent systems introduce coordination, latency and debugging complexity. They are not automatically better than a single agent.

## 29.8 Agent Safety

- Restrict tool permissions.
- Validate inputs.
- Limit execution steps.
- Protect secrets.
- Require approval for sensitive actions.
- Treat retrieved content as untrusted.
- Log important operations.
- Prevent unauthorized data access.

---

# 30. MCP – MODEL CONTEXT PROTOCOL

## 30.1 What is MCP?

MCP stands for Model Context Protocol.

It is an open protocol that standardizes how AI applications connect to external tools and context providers.

## 30.2 Architecture

Main components:

- Host
- Client
- Server

Host:
- The AI application users interact with.

Client:
- Manages communication between the host and an MCP server.

Server:
- Exposes tools, resources and prompts.

## 30.3 MCP Capabilities

Tools:
- Functions an AI application can invoke.

Resources:
- Context or data exposed by a server.

Prompts:
- Reusable prompt templates or workflows.

## 30.4 Transport

Common transport concepts include:

- Standard input/output (stdio)
- Streamable HTTP

The transport determines how the client and server communicate.

## 30.5 MCP Workflow

1. AI host connects to an MCP server.
2. Client discovers available capabilities.
3. Model receives relevant tool descriptions.
4. Model requests a tool.
5. Client invokes the server.
6. Server returns a result.
7. Host provides the result to the model.

## 30.6 Building an MCP Server

Basic development process:

1. Choose a supported SDK.
2. Create an MCP server.
3. Define tools and input schemas.
4. Implement tool handlers.
5. Connect to permitted external services.
6. Configure transport.
7. Test using an MCP client.
8. Add authentication and access controls where necessary.

## 30.7 MCP Security

- Validate tool inputs.
- Restrict filesystem access.
- Protect credentials.
- Authenticate remote connections.
- Apply least privilege.
- Require confirmation for destructive actions.
- Treat tool output as untrusted data.

---

# 31. N8N AUTOMATION

## 31.1 What is n8n?

n8n is a workflow automation platform that connects services and automates processes.

It supports visual workflows and code-based customization.

## 31.2 Workflow

A workflow is a sequence of connected nodes.

Example:

```text
Trigger
   ↓
Get Data
   ↓
Process Data
   ↓
Call API
   ↓
Send Notification
```

## 31.3 Nodes

Common node types:
- Trigger nodes
- HTTP Request
- Webhook
- Code
- IF
- Switch
- Merge
- Database nodes
- AI nodes

## 31.4 Triggers

Triggers start workflows.

Examples:
- Schedule
- Webhook
- New email
- New database record
- Manual execution

## 31.5 Webhooks

A webhook is an HTTP callback triggered by an event.

Example:

1. An external service completes an event.
2. It sends an HTTP request to an n8n webhook URL.
3. n8n receives the payload.
4. The workflow executes.

## 31.6 Expressions

Expressions dynamically reference workflow data.

They allow values from earlier nodes to be used in later nodes.

## 31.7 HTTP Request Node

Used to call external APIs.

Important:
- Method
- URL
- Headers
- Query parameters
- Request body
- Authentication
- Response handling

## 31.8 AI Workflows

Example:

1. Receive customer message.
2. Extract information using an LLM.
3. Classify the request.
4. Search a knowledge base.
5. Generate a response.
6. Send for human approval.
7. Deliver response.

## 31.9 Error Handling

Important concepts:
- Retry
- Timeout
- Error workflows
- Logging
- Failure notifications
- Duplicate execution prevention

---

# 32. SOFTWARE DESIGN AND ARCHITECTURE

## 32.1 What is Software Architecture?

Software architecture defines the major components of an application and how they interact.

It influences:
- Maintainability
- Scalability
- Performance
- Security
- Reliability

## 32.2 Monolithic Architecture

The application is built as one deployable unit.

Advantages:
- Simpler initial development
- Easier deployment
- Less distributed-system complexity

Disadvantages:
- Large codebase can become difficult to maintain.
- Components may become tightly coupled.
- Independent scaling can be difficult.

## 32.3 Microservices

An application is split into independently deployable services.

Advantages:
- Independent deployment
- Independent scaling
- Clear service ownership

Disadvantages:
- Network complexity
- Distributed failures
- Monitoring complexity
- Data consistency challenges
- Operational overhead

Microservices are not automatically better than monoliths.

## 32.4 MVC Architecture

MVC stands for:

- Model
- View
- Controller

Model:
- Handles data and business rules.

View:
- Handles presentation.

Controller:
- Handles incoming requests and coordinates operations.

## 32.5 Layered Architecture

Typical layers:

```text
Client
  ↓
Controller
  ↓
Service
  ↓
Repository
  ↓
Database
```

Controller:
- Handles HTTP requests.

Service:
- Contains business logic.

Repository:
- Handles data access.

Database:
- Stores persistent data.

## 32.6 Separation of Concerns

Each module should have a clear responsibility.

Benefits:
- Easier testing
- Better maintainability
- Reduced coupling
- Improved readability

## 32.7 SOLID Principles

### S – Single Responsibility Principle
A class or module should have one main responsibility.

### O – Open/Closed Principle
Software components should be open for extension but closed for unnecessary modification.

### L – Liskov Substitution Principle
Subtypes should be usable wherever their base types are expected without breaking correctness.

### I – Interface Segregation Principle
Prefer smaller, focused interfaces instead of large interfaces that force unnecessary dependencies.

### D – Dependency Inversion Principle
High-level modules should depend on abstractions rather than concrete low-level implementations.

## 32.8 DRY, KISS and YAGNI

DRY:
- Don't Repeat Yourself.

KISS:
- Keep It Simple.

YAGNI:
- You Aren't Gonna Need It.

Avoid unnecessary abstraction and premature complexity.

## 32.9 Design Patterns

Common patterns:

- Singleton
- Factory
- Builder
- Strategy
- Observer
- Adapter
- Decorator
- Repository
- Dependency Injection

Understand the problem each pattern solves rather than memorizing definitions alone.

## 32.10 Dependency Injection

Dependency Injection provides an object or function with the dependencies it needs rather than making it construct everything itself.

Benefits:
- Loose coupling
- Easier testing
- Flexible implementations

## 32.11 System Design Basics

Understand:

- Functional requirements
- Non-functional requirements
- Scalability
- Availability
- Reliability
- Latency
- Throughput
- Caching
- Load balancing
- Database selection
- Replication
- Partitioning
- Message queues
- Rate limiting
- Monitoring

Basic system design process:

1. Clarify requirements.
2. Estimate traffic and data.
3. Define APIs.
4. Design data models.
5. Draw high-level architecture.
6. Identify bottlenecks.
7. Discuss scaling and failure handling.

---

# 33. TESTING AND DEBUGGING

## 33.1 Why Testing?

Testing checks whether software behaves as expected.

Benefits:
- Finds bugs
- Prevents regressions
- Improves reliability
- Makes refactoring safer

## 33.2 Unit Testing

Tests a small unit of code in isolation.

Example:

```javascript
function add(a, b) {
    return a + b;
}
```

Test:

```javascript
expect(add(2, 3)).toBe(5);
```

## 33.3 Integration Testing

Tests whether multiple components work together.

Example:
- API endpoint
- Database
- Authentication middleware

## 33.4 End-to-End Testing

Tests a complete user workflow.

Example:
1. Open login page.
2. Enter credentials.
3. Submit.
4. Verify dashboard appears.

## 33.5 Testing Tools

JavaScript:
- Jest
- Vitest
- Playwright
- Cypress

Python:
- Pytest
- unittest

API testing:
- Postman
- Bruno
- HTTP clients

## 33.6 Mocking

Mocking replaces a real dependency with a controlled test implementation.

Useful for:
- External APIs
- Database operations
- Time-dependent functions
- Email services

## 33.7 Test Types

- Unit
- Integration
- End-to-end
- Regression
- Smoke
- Performance
- Security

## 33.8 Debugging

Common tools:
- Browser DevTools
- Console
- Breakpoints
- Node.js debugger
- Python debugger
- Network tab
- Server logs
- Database query logs

## 33.9 Debugging Process

1. Reproduce the issue.
2. Identify expected behavior.
3. Identify actual behavior.
4. Check logs and errors.
5. Isolate the failing component.
6. Inspect inputs and state.
7. Fix the root cause.
8. Add a regression test.

---

# 34. COMPUTER SCIENCE FUNDAMENTALS

## 34.1 Operating Systems

An operating system manages hardware and software resources.

Examples:
- Windows
- Linux
- macOS

Responsibilities:
- Process management
- Memory management
- File systems
- Device management
- Security
- Scheduling

## 34.2 Process vs Thread

Process:
- An executing program with its own memory space.

Thread:
- An execution unit within a process.
- Threads in a process typically share memory.

## 34.3 Concurrency vs Parallelism

Concurrency:
- Multiple tasks make progress during overlapping periods.

Parallelism:
- Multiple tasks execute simultaneously.

## 34.4 Memory Management

Important concepts:
- Stack
- Heap
- Allocation
- Deallocation
- Garbage collection
- Memory leaks
- References

## 34.5 Deadlock

A deadlock occurs when processes or threads wait indefinitely for resources held by each other.

Four classic conditions:

1. Mutual exclusion
2. Hold and wait
3. No preemption
4. Circular wait

## 34.6 Networking

Important concepts:
- IP address
- MAC address
- Port
- Router
- Switch
- DNS
- TCP
- UDP
- HTTP
- HTTPS

## 34.7 TCP vs UDP

| TCP | UDP |
|---|---|
| Connection-oriented | Connectionless |
| Reliable ordered delivery | No built-in delivery guarantee |
| Retransmission and flow control | Lower protocol overhead |
| Common for HTTP applications | Common for real-time media and DNS |

## 34.8 OSI Model

Seven layers:

1. Physical
2. Data Link
3. Network
4. Transport
5. Session
6. Presentation
7. Application

Understand the purpose of each layer and examples of related protocols.

## 34.9 Compiler vs Interpreter

Compiler:
- Translates source code into another form before execution.

Interpreter:
- Executes code through an interpreter runtime.

Modern languages and runtimes often use a combination of interpretation, compilation and optimization.

## 34.10 Database Transactions

Understand:
- ACID
- Isolation levels
- Locks
- Deadlocks
- Commit
- Rollback
- Concurrency control

---

# 35. PRACTICAL PROJECTS

The goal is to combine these technologies into working applications.

## PROJECT 1: ResolveAI

A full-stack AI-powered application.

Suggested stack:
- Next.js
- Tailwind CSS
- Redux Toolkit where needed
- FastAPI or Express.js
- PostgreSQL
- Prisma
- OpenAI API
- Authentication
- Docker

Features:
- User registration and login
- Dashboard
- AI chat
- Conversation history
- Document upload
- AI document analysis
- Search
- Usage tracking
- Role-based access
- Error handling

Concepts practiced:
- Frontend
- Backend
- API development
- Authentication
- Database design
- AI integration
- Deployment

## PROJECT 2: TradeOn

A trading alert and analysis platform.

Suggested stack:
- Next.js
- Tailwind CSS
- Python or Node.js backend
- PostgreSQL
- Redis
- Socket.IO
- Market data API
- Charting library

Features:
- Watchlists
- Market data retrieval
- Multi-timeframe analysis
- Alert generation
- Real-time notifications
- User preferences
- Alert history
- Dashboard

Concepts practiced:
- API integration
- Background processing
- Real-time systems
- Caching
- Data processing
- Database design

## PROJECT 3: Real-Time Chat Application

Suggested stack:
- React
- Node.js
- Express
- Socket.IO
- MongoDB or PostgreSQL
- JWT

Features:
- User authentication
- One-to-one messaging
- Group chats
- Online status
- Typing indicators
- Message history
- Notifications

Concepts practiced:
- WebSockets
- Authentication
- Database relationships
- Real-time event handling

## PROJECT 4: AI Document Assistant

Suggested stack:
- Next.js
- FastAPI
- PostgreSQL with pgvector or another vector database
- OpenAI API
- Object storage

Features:
- Upload documents
- Extract text
- Split into chunks
- Generate embeddings
- Store vectors
- Ask questions
- Retrieve relevant passages
- Generate grounded answers

Concepts practiced:
- RAG
- Embeddings
- Vector search
- AI integration
- File handling

## PROJECT 5: SaaS Dashboard

Suggested stack:
- Next.js
- Redux Toolkit
- Tailwind
- PostgreSQL
- Prisma
- Authentication
- Docker

Features:
- User management
- Admin dashboard
- Analytics
- Subscription concepts
- Role-based access
- Search and filtering
- Pagination
- Export reports

Concepts practiced:
- Full-stack architecture
- State management
- Database operations
- Authentication
- Production deployment

---

# 36. TECHNICAL INTERVIEW PREPARATION

## Programming Questions

Prepare explanations for:
- Python data types
- OOP principles
- Mutable vs immutable
- JavaScript scope
- Hoisting
- Closures
- Promises
- Event loop
- Async/await
- Array methods

## DSA Questions

Be able to explain:
- Time and space complexity
- Hashing
- Two pointers
- Sliding window
- Prefix sums
- Binary search
- Sorting
- Stack and queue
- Recursion
- Basic DP

## Frontend Questions

Prepare:
- HTML semantics
- CSS box model
- Flexbox vs Grid
- JavaScript DOM
- React components
- Props vs state
- Hooks
- useEffect
- State management
- React rendering
- Next.js rendering strategies
- Server vs Client Components

## Backend Questions

Prepare:
- Node.js architecture
- Express middleware
- REST APIs
- Authentication
- JWT
- Sessions
- Error handling
- API validation
- GraphQL
- WebSockets
- Database connections

## Database Questions

Prepare:
- SQL joins
- Normalization
- Indexes
- Transactions
- ACID
- SQL vs NoSQL
- MongoDB aggregation
- Prisma
- Redis caching

## DevOps Questions

Prepare:
- Git workflows
- Docker images vs containers
- Docker Compose
- CI/CD
- Environment variables
- Deployment
- Monitoring

## AI Questions

Prepare:
- LLMs
- Tokens
- Context windows
- Prompt engineering
- Embeddings
- RAG
- Vector databases
- Function calling
- AI agents
- MCP

## Project Explanation

For every project, be ready to explain:

1. What problem does it solve?
2. Why did you choose this technology?
3. What is the architecture?
4. How does the frontend communicate with the backend?
5. How is data stored?
6. How does authentication work?
7. What was the most difficult challenge?
8. How did you debug it?
9. How did you optimize performance?
10. How would you scale it?

---

# 37. QUICK REVISION: IMPORTANT COMPARISONS

| Concepts | Main Difference |
|---|---|
| List vs Tuple | Mutable vs immutable |
| Set vs Dictionary | Unique values vs key-value pairs |
| `==` vs `is` | Equality vs identity |
| `var` vs `let` vs `const` | Different declaration and scope behavior |
| `map` vs `filter` | Transform vs select |
| `slice` vs `splice` | Non-mutating extraction vs mutation |
| Callback vs Promise | Function-based async handling vs promise-based abstraction |
| Promise vs async/await | Promise object vs syntax for working with promises |
| SQL vs NoSQL | Relational vs non-relational data models |
| GET vs POST | Retrieve vs submit/create |
| PUT vs PATCH | Replace vs partially update |
| Authentication vs Authorization | Identity vs permission |
| Session vs JWT | Server-managed session vs token-based claims |
| REST vs GraphQL | Resource-oriented API vs query language |
| HTTP vs WebSocket | Request-response vs bidirectional communication |
| React vs Next.js | UI library vs React framework |
| CSR vs SSR | Browser rendering vs server rendering |
| Server vs Client Components | Server-oriented rendering vs interactive client-side components |
| Context vs Redux | Built-in context sharing vs dedicated state management |
| Flask vs FastAPI | Lightweight flexible framework vs modern API-focused framework |
| SQL JOIN vs Subquery | Combine tables vs nested query |
| Index vs Table Scan | Indexed lookup vs scanning rows |
| Embedding vs Referencing | Store related data together vs link separate documents |
| Docker Image vs Container | Template vs running instance |
| Git Merge vs Rebase | Combine histories vs replay commits |
| CI vs CD | Automated integration/testing vs delivery/deployment |
| AI vs ML | Broad intelligence field vs learning from data |
| LLM vs Agent | Language model vs system using a model to take actions |
| RAG vs Fine-tuning | Retrieve external context vs modify model behavior through training |
| MCP vs Function Calling | Standardized tool/context protocol vs model requesting application-defined functions |

---

# 38. FINAL REVISION CHECKLIST

Use this checklist to track your progress.

## Programming

- [ ] Python fundamentals
- [ ] Python OOP
- [ ] Python advanced concepts
- [ ] JavaScript fundamentals
- [ ] JavaScript asynchronous programming
- [ ] JavaScript advanced concepts

## DSA

- [ ] Complexity analysis
- [ ] Arrays and strings
- [ ] Hashing
- [ ] Two pointers
- [ ] Sliding window
- [ ] Prefix sum
- [ ] Binary search
- [ ] Sorting
- [ ] Matrices
- [ ] Linked lists
- [ ] Stack and queue
- [ ] Recursion and backtracking
- [ ] Greedy
- [ ] Trees and BST
- [ ] Heap
- [ ] Bit manipulation
- [ ] Mathematics
- [ ] 1D Dynamic Programming

## Frontend

- [ ] HTML
- [ ] CSS
- [ ] Responsive design
- [ ] Web fundamentals
- [ ] React
- [ ] Next.js
- [ ] Tailwind CSS
- [ ] UI libraries
- [ ] Redux Toolkit

## Backend

- [ ] Node.js
- [ ] Express.js
- [ ] Flask
- [ ] FastAPI
- [ ] REST APIs
- [ ] GraphQL
- [ ] Socket.IO

## Databases

- [ ] SQL
- [ ] PostgreSQL
- [ ] MongoDB
- [ ] Mongoose
- [ ] Prisma
- [ ] Redis

## Security

- [ ] Authentication
- [ ] Authorization
- [ ] JWT
- [ ] Sessions
- [ ] OAuth
- [ ] Supabase Auth
- [ ] Web security

## DevOps

- [ ] Git
- [ ] GitHub
- [ ] Docker
- [ ] Docker Compose
- [ ] GitHub Actions
- [ ] CI/CD
- [ ] Deployment
- [ ] Monitoring

## AI Engineering

- [ ] LLM fundamentals
- [ ] OpenAI API
- [ ] Prompt engineering
- [ ] Structured outputs
- [ ] Embeddings
- [ ] Vector databases
- [ ] RAG
- [ ] AI agents
- [ ] MCP
- [ ] n8n

## Software Engineering

- [ ] Architecture
- [ ] SOLID principles
- [ ] Design patterns
- [ ] System design basics
- [ ] Unit testing
- [ ] Integration testing
- [ ] End-to-end testing
- [ ] Debugging
- [ ] Computer science fundamentals

## Projects

- [ ] ResolveAI
- [ ] TradeOn
- [ ] Real-time Chat
- [ ] AI Document Assistant
- [ ] SaaS Dashboard

---

# OUR LEARNING RULES

1. Understand concepts before memorizing syntax.
2. Write code instead of only reading notes.
3. Use JavaScript for frontend and Node.js development.
4. Use Python for DSA, automation and Python backend development.
5. Don't waste time solving hundreds of repetitive DSA questions.
6. Understand common patterns and their complexity.
7. Build features independently before looking at solutions.
8. Use Git consistently.
9. Test and debug your own code.
10. Understand the reason behind every technology choice.
11. Don't add technologies to projects just to make the stack look impressive.
12. Prioritize building, debugging and deploying working applications.

**END GOAL: Become an independent software engineer capable of designing, building, testing, deploying and maintaining full-stack applications, including AI-powered applications.**
