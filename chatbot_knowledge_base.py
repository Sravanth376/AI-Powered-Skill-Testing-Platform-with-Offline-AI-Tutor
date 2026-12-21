"""
Programming knowledge base for RAG.
Contains detailed Q&A, explanations, and code examples for Python, Java, C, C++.
"""

KNOWLEDGE_BASE = [

    # ============================================================
    # PYTHON — FUNDAMENTALS
    # ============================================================
    {
        "id": "py_001",
        "topic": "What is Python",
        "language": "python",
        "content": """Python is a high-level, interpreted, general-purpose programming language created by Guido van Rossum in 1991.
Key features:
- Simple, readable syntax (uses indentation instead of braces)
- Dynamically typed (no need to declare variable types)
- Interpreted (runs line by line via CPython interpreter)
- Supports multiple paradigms: OOP, functional, procedural
- Massive standard library + ecosystem (NumPy, Django, Flask, TensorFlow, etc.)
- Cross-platform: runs on Windows, Linux, macOS
- Used in: web development, data science, AI/ML, automation, scripting, scientific computing

Example:
```python
# Hello World in Python
print("Hello, World!")

# Variables
x = 10
name = "Alice"
pi = 3.14
is_valid = True

# If-else
if x > 5:
    print("Greater")
else:
    print("Smaller or equal")
```
Python uses indentation (4 spaces) to define code blocks."""
    },
    {
        "id": "py_002",
        "topic": "Python data types",
        "language": "python",
        "content": """Python built-in data types:
1. int - integers: x = 42
2. float - decimals: pi = 3.14
3. str - strings: name = "Alice"
4. bool - True/False
5. list - ordered mutable: [1, 2, 3]
6. tuple - ordered immutable: (1, 2, 3)
7. dict - key-value: {"a": 1}
8. set - unique elements: {1, 2, 3}
9. None - null value

Type checking: type(x), isinstance(x, int)
Type conversion: int("42"), str(42), float("3.14"), list((1,2,3))"""
    },
    {
        "id": "py_003",
        "topic": "Python functions",
        "language": "python",
        "content": """Functions in Python:
```python
# Basic function
def greet(name):
    return f"Hello, {name}!"

# Default arguments
def power(base, exp=2):
    return base ** exp

# *args and **kwargs
def total(*args):
    return sum(args)

def display(**kwargs):
    for k, v in kwargs.items():
        print(f"{k}: {v}")

# Lambda
square = lambda x: x * x

# Recursive
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
```"""
    },
    {
        "id": "py_004",
        "topic": "Python list operations",
        "language": "python",
        "content": """List operations in Python:
```python
lst = [3, 1, 4, 1, 5, 9, 2, 6]

# Basic operations
lst.append(7)         # add to end
lst.insert(0, 0)      # insert at index
lst.pop()             # remove last
lst.remove(1)         # remove first occurrence
lst.sort()            # sort in-place
lst.reverse()         # reverse in-place
sorted_lst = sorted(lst)  # returns new sorted list
length = len(lst)

# Slicing
first3 = lst[:3]
last3 = lst[-3:]
reversed_lst = lst[::-1]
every_other = lst[::2]

# List comprehension
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]

# Map, filter
doubled = list(map(lambda x: x*2, lst))
positives = list(filter(lambda x: x > 0, lst))
```"""
    },
    {
        "id": "py_005",
        "topic": "Python OOP classes objects",
        "language": "python",
        "content": """Object-Oriented Programming in Python:
```python
class Animal:
    species = "Mammal"  # class variable

    def __init__(self, name, age):
        self.name = name    # instance variable
        self.age = age

    def speak(self):        # method
        return f"{self.name} makes a sound"

    def __str__(self):      # string representation
        return f"Animal({self.name}, {self.age})"

# Inheritance
class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def speak(self):        # method overriding
        return f"{self.name} barks!"

    @classmethod
    def from_dict(cls, data):   # class method
        return cls(data['name'], data['age'], data['breed'])

    @staticmethod
    def is_loyal():             # static method
        return True

# Usage
dog = Dog("Rex", 3, "Labrador")
print(dog.speak())     # Rex barks!
print(isinstance(dog, Animal))  # True

# Encapsulation
class BankAccount:
    def __init__(self):
        self.__balance = 0    # private

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    @property
    def balance(self):        # property getter
        return self.__balance
```"""
    },
    {
        "id": "py_006",
        "topic": "Python file I/O read write",
        "language": "python",
        "content": """File operations in Python:
```python
# Writing to a file
with open("data.txt", "w") as f:
    f.write("Hello, World!\\n")
    f.writelines(["Line 1\\n", "Line 2\\n"])

# Reading from a file
with open("data.txt", "r") as f:
    content = f.read()        # entire file as string
    # OR
    lines = f.readlines()     # list of lines
    # OR
    for line in f:            # iterate line by line
        print(line.strip())

# Appending to file
with open("data.txt", "a") as f:
    f.write("New line\\n")

# Working with JSON
import json
data = {"name": "Alice", "age": 30}
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)
with open("data.json") as f:
    loaded = json.load(f)
```"""
    },
    {
        "id": "py_007",
        "topic": "Python exception handling try except",
        "language": "python",
        "content": """Exception handling in Python:
```python
try:
    x = int(input("Enter a number: "))
    result = 10 / x
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Invalid input!")
except (TypeError, KeyError) as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
else:
    print("No exceptions occurred")
finally:
    print("This always runs")

# Raising exceptions
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age seems unrealistic")
    return age

# Custom exception
class InsufficientFundsError(Exception):
    def __init__(self, amount):
        super().__init__(f"Insufficient funds: need {amount}")
        self.amount = amount
```"""
    },
    {
        "id": "py_008",
        "topic": "Python sorting algorithms bubble sort selection sort merge sort",
        "language": "python",
        "content": """Sorting algorithms in Python:
```python
# Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

# Selection Sort
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
    return arr

# Merge Sort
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
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)
```"""
    },
    {
        "id": "py_009",
        "topic": "Python linked list implementation",
        "language": "python",
        "content": """Linked List implementation in Python:
```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def delete(self, data):
        if not self.head:
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        return " -> ".join(elements)

    def reverse(self):
        prev, current = None, self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def length(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

# Usage
ll = LinkedList()
ll.append(1); ll.append(2); ll.append(3)
print(ll.display())  # 1 -> 2 -> 3
ll.reverse()
print(ll.display())  # 3 -> 2 -> 1
```"""
    },
    {
        "id": "py_010",
        "topic": "Python factorial fibonacci prime",
        "language": "python",
        "content": """Common Python programs:

```python
# Factorial
def factorial(n):
    if n < 0: raise ValueError("Negative number")
    if n <= 1: return 1
    return n * factorial(n - 1)

# Fibonacci sequence
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b

# Fibonacci using memoization
from functools import lru_cache
@lru_cache(maxsize=None)
def fib(n):
    if n < 2: return n
    return fib(n-1) + fib(n-2)

# Check Prime
def is_prime(n):
    if n < 2: return False
    if n == 2: return True
    if n % 2 == 0: return False
    for i in range(3, int(n**0.5)+1, 2):
        if n % i == 0: return False
    return True

# Sieve of Eratosthenes
def sieve(limit):
    primes = [True] * (limit + 1)
    primes[0] = primes[1] = False
    for i in range(2, int(limit**0.5) + 1):
        if primes[i]:
            for j in range(i*i, limit+1, i):
                primes[j] = False
    return [i for i, p in enumerate(primes) if p]

# Palindrome check
def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

# Reverse a string
def reverse_string(s):
    return s[::-1]
```"""
    },

    # ============================================================
    # JAVA — FUNDAMENTALS
    # ============================================================
    {
        "id": "java_001",
        "topic": "What is Java",
        "language": "java",
        "content": """Java is a high-level, object-oriented, class-based programming language designed by James Gosling at Sun Microsystems in 1995.
Key features:
- Write Once, Run Anywhere (WORA): Java bytecode runs on any JVM
- Strongly typed, statically typed
- Object-oriented: everything is inside a class
- Automatic garbage collection (no manual memory management)
- Platform-independent via JVM (Java Virtual Machine)
- Used in: enterprise applications, Android apps, web backends, big data (Hadoop, Spark)
- Robust, secure, multi-threaded

Example:
```java
public class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
        
        // Variables
        int x = 10;
        String name = "Alice";
        double pi = 3.14;
        boolean isValid = true;
        
        // If-else
        if (x > 5) {
            System.out.println("Greater");
        } else {
            System.out.println("Smaller");
        }
    }
}
```"""
    },
    {
        "id": "java_002",
        "topic": "Java OOP inheritance polymorphism encapsulation abstraction",
        "language": "java",
        "content": """Object-Oriented Programming in Java:
```java
// Encapsulation
public class BankAccount {
    private double balance;

    public BankAccount(double initialBalance) {
        this.balance = initialBalance;
    }

    public void deposit(double amount) {
        if (amount > 0) balance += amount;
    }

    public double getBalance() { return balance; }
}

// Inheritance and Polymorphism
public abstract class Shape {
    public abstract double area();
    public void display() {
        System.out.println("Area: " + area());
    }
}

public class Circle extends Shape {
    private double radius;
    public Circle(double r) { this.radius = r; }
    @Override
    public double area() { return Math.PI * radius * radius; }
}

public class Rectangle extends Shape {
    private double width, height;
    public Rectangle(double w, double h) { width = w; height = h; }
    @Override
    public double area() { return width * height; }
}

// Interface
public interface Drawable {
    void draw();
    default String getColor() { return "black"; }
}

// Usage
Shape[] shapes = { new Circle(5), new Rectangle(4, 6) };
for (Shape s : shapes) {
    s.display();   // Polymorphism
}
```"""
    },
    {
        "id": "java_003",
        "topic": "Java linked list add two linked lists",
        "language": "java",
        "content": """Linked List operations in Java — including adding two linked lists:
```java
class Node {
    int data;
    Node next;
    Node(int d) { data = d; next = null; }
}

class LinkedList {
    Node head;

    // Add node to end
    void append(int data) {
        Node newNode = new Node(data);
        if (head == null) { head = newNode; return; }
        Node last = head;
        while (last.next != null) last = last.next;
        last.next = newNode;
    }

    // Print list
    void print() {
        Node curr = head;
        while (curr != null) {
            System.out.print(curr.data + " -> ");
            curr = curr.next;
        }
        System.out.println("null");
    }

    // ADD TWO LINKED LISTS (treating as numbers)
    // e.g., 3->2->1 + 4->5 = 3->6->6 (123 + 45 = 168)
    static LinkedList addTwoLists(LinkedList l1, LinkedList l2) {
        Node p = l1.head, q = l2.head;
        LinkedList result = new LinkedList();
        Node dummy = new Node(0);
        Node current = dummy;
        int carry = 0;

        while (p != null || q != null || carry != 0) {
            int sum = carry;
            if (p != null) { sum += p.data; p = p.next; }
            if (q != null) { sum += q.data; q = q.next; }
            carry = sum / 10;
            current.next = new Node(sum % 10);
            current = current.next;
        }
        result.head = dummy.next;
        return result;
    }

    // CONCATENATE two linked lists
    static LinkedList merge(LinkedList l1, LinkedList l2) {
        LinkedList result = new LinkedList();
        Node curr = l1.head;
        while (curr != null) { result.append(curr.data); curr = curr.next; }
        curr = l2.head;
        while (curr != null) { result.append(curr.data); curr = curr.next; }
        return result;
    }
}

// Main
public class Main {
    public static void main(String[] args) {
        LinkedList l1 = new LinkedList();
        l1.append(3); l1.append(2); l1.append(1);  // 123

        LinkedList l2 = new LinkedList();
        l2.append(4); l2.append(5);                  // 45

        System.out.print("List 1: "); l1.print();
        System.out.print("List 2: "); l2.print();

        LinkedList sum = LinkedList.addTwoLists(l1, l2);
        System.out.print("Sum:    "); sum.print();   // 1->6->1 (168)

        LinkedList merged = LinkedList.merge(l1, l2);
        System.out.print("Merged: "); merged.print();
    }
}
```"""
    },
    {
        "id": "java_004",
        "topic": "Java sorting bubble sort merge sort quick sort",
        "language": "java",
        "content": """Sorting algorithms in Java:
```java
import java.util.Arrays;

public class Sorting {

    // Bubble Sort
    static void bubbleSort(int[] arr) {
        int n = arr.length;
        for (int i = 0; i < n-1; i++)
            for (int j = 0; j < n-i-1; j++)
                if (arr[j] > arr[j+1]) {
                    int temp = arr[j]; arr[j] = arr[j+1]; arr[j+1] = temp;
                }
    }

    // Merge Sort
    static void mergeSort(int[] arr, int l, int r) {
        if (l < r) {
            int m = (l + r) / 2;
            mergeSort(arr, l, m);
            mergeSort(arr, m+1, r);
            merge(arr, l, m, r);
        }
    }

    static void merge(int[] arr, int l, int m, int r) {
        int[] left = Arrays.copyOfRange(arr, l, m+1);
        int[] right = Arrays.copyOfRange(arr, m+1, r+1);
        int i = 0, j = 0, k = l;
        while (i < left.length && j < right.length)
            arr[k++] = left[i] <= right[j] ? left[i++] : right[j++];
        while (i < left.length) arr[k++] = left[i++];
        while (j < right.length) arr[k++] = right[j++];
    }

    // Quick Sort
    static void quickSort(int[] arr, int low, int high) {
        if (low < high) {
            int pi = partition(arr, low, high);
            quickSort(arr, low, pi-1);
            quickSort(arr, pi+1, high);
        }
    }

    static int partition(int[] arr, int low, int high) {
        int pivot = arr[high], i = low - 1;
        for (int j = low; j < high; j++) {
            if (arr[j] <= pivot) {
                i++;
                int t = arr[i]; arr[i] = arr[j]; arr[j] = t;
            }
        }
        int t = arr[i+1]; arr[i+1] = arr[high]; arr[high] = t;
        return i + 1;
    }

    public static void main(String[] args) {
        int[] arr = {64, 34, 25, 12, 22, 11, 90};
        bubbleSort(arr.clone());
        mergeSort(arr, 0, arr.length-1);
        quickSort(arr, 0, arr.length-1);
        System.out.println(Arrays.toString(arr));
    }
}
```"""
    },

    # ============================================================
    # C — FUNDAMENTALS
    # ============================================================
    {
        "id": "c_001",
        "topic": "What is C programming language",
        "language": "c",
        "content": """C is a general-purpose, procedural programming language developed by Dennis Ritchie at Bell Labs in 1972.
Key features:
- Low-level memory access via pointers
- Compiled language (fast execution)
- Portable code
- Basis for many modern languages (C++, Java, Python implemented in C)
- System-level programming: OS kernels (Linux), embedded systems, drivers
- Manual memory management: malloc, free

Example:
```c
#include <stdio.h>

int main() {
    printf("Hello, World!\\n");
    
    // Variables
    int x = 10;
    float pi = 3.14;
    char name[] = "Alice";
    
    // If-else
    if (x > 5) {
        printf("Greater\\n");
    } else {
        printf("Smaller\\n");
    }
    
    return 0;
}
```"""
    },
    {
        "id": "c_002",
        "topic": "C pointers pointer arithmetic",
        "language": "c",
        "content": """Pointers in C:
```c
#include <stdio.h>

int main() {
    int x = 42;
    int *ptr = &x;      // ptr holds address of x

    printf("Value: %d\\n", x);        // 42
    printf("Address: %p\\n", ptr);    // memory address
    printf("Via ptr: %d\\n", *ptr);   // 42 (dereference)

    *ptr = 100;          // modify x through pointer
    printf("New x: %d\\n", x);        // 100

    // Pointer arithmetic
    int arr[] = {10, 20, 30, 40, 50};
    int *p = arr;
    for (int i = 0; i < 5; i++) {
        printf("%d ", *(p + i));
    }

    // Double pointer
    int **dptr = &ptr;
    printf("\\nVia dptr: %d\\n", **dptr);

    // NULL pointer
    int *null_ptr = NULL;
    if (null_ptr == NULL) printf("Null pointer\\n");

    return 0;
}
```"""
    },
    {
        "id": "c_003",
        "topic": "C linked list add two linked lists",
        "language": "c",
        "content": """C program to add two linked lists:
```c
#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

// Create a new node
struct Node* newNode(int data) {
    struct Node* node = (struct Node*)malloc(sizeof(struct Node));
    node->data = data;
    node->next = NULL;
    return node;
}

// Add node at end
void append(struct Node** head, int data) {
    struct Node* newN = newNode(data);
    if (*head == NULL) { *head = newN; return; }
    struct Node* last = *head;
    while (last->next != NULL) last = last->next;
    last->next = newN;
}

// Print linked list
void printList(struct Node* head) {
    while (head != NULL) {
        printf("%d", head->data);
        if (head->next) printf(" -> ");
        head = head->next;
    }
    printf("\\n");
}

// ADD TWO LINKED LISTS (digit by digit, like adding numbers)
// Each node is a digit. 1->2->3 represents 123.
struct Node* addTwoLists(struct Node* l1, struct Node* l2) {
    struct Node* dummy = newNode(0);
    struct Node* curr = dummy;
    int carry = 0;

    while (l1 != NULL || l2 != NULL || carry != 0) {
        int sum = carry;
        if (l1 != NULL) { sum += l1->data; l1 = l1->next; }
        if (l2 != NULL) { sum += l2->data; l2 = l2->next; }
        carry = sum / 10;
        curr->next = newNode(sum % 10);
        curr = curr->next;
    }

    struct Node* result = dummy->next;
    free(dummy);
    return result;
}

// MERGE / CONCATENATE two linked lists
struct Node* mergeLists(struct Node* l1, struct Node* l2) {
    if (l1 == NULL) return l2;
    struct Node* tail = l1;
    while (tail->next != NULL) tail = tail->next;
    tail->next = l2;
    return l1;
}

// Free memory
void freeList(struct Node* head) {
    while (head) {
        struct Node* next = head->next;
        free(head);
        head = next;
    }
}

int main() {
    struct Node* l1 = NULL;
    struct Node* l2 = NULL;

    // List 1: 3 -> 2 -> 1  (represents 123)
    append(&l1, 3); append(&l1, 2); append(&l1, 1);

    // List 2: 4 -> 5  (represents 45)
    append(&l2, 4); append(&l2, 5);

    printf("List 1: "); printList(l1);
    printf("List 2: "); printList(l2);

    struct Node* result = addTwoLists(l1, l2);
    printf("Sum:    "); printList(result);   // 7 -> 7 -> 1 (168)

    freeList(result);
    
    // Demonstrate merge (fresh lists)
    struct Node* a = NULL;
    struct Node* b = NULL;
    append(&a, 1); append(&a, 2); append(&a, 3);
    append(&b, 4); append(&b, 5);

    struct Node* merged = mergeLists(a, b);
    printf("Merged: "); printList(merged);   // 1->2->3->4->5
    freeList(merged);

    return 0;
}
```"""
    },
    {
        "id": "c_004",
        "topic": "C sorting bubble sort selection sort insertion sort",
        "language": "c",
        "content": """Sorting algorithms in C:
```c
#include <stdio.h>

// Bubble Sort
void bubbleSort(int arr[], int n) {
    int i, j, temp;
    for (i = 0; i < n-1; i++)
        for (j = 0; j < n-i-1; j++)
            if (arr[j] > arr[j+1]) {
                temp = arr[j]; arr[j] = arr[j+1]; arr[j+1] = temp;
            }
}

// Selection Sort
void selectionSort(int arr[], int n) {
    int i, j, min_idx, temp;
    for (i = 0; i < n-1; i++) {
        min_idx = i;
        for (j = i+1; j < n; j++)
            if (arr[j] < arr[min_idx]) min_idx = j;
        temp = arr[min_idx]; arr[min_idx] = arr[i]; arr[i] = temp;
    }
}

// Insertion Sort
void insertionSort(int arr[], int n) {
    int i, key, j;
    for (i = 1; i < n; i++) {
        key = arr[i];
        j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j+1] = arr[j]; j--;
        }
        arr[j+1] = key;
    }
}

void printArray(int arr[], int n) {
    for (int i = 0; i < n; i++) printf("%d ", arr[i]);
    printf("\\n");
}

int main() {
    int arr[] = {64, 34, 25, 12, 22, 11, 90};
    int n = sizeof(arr)/sizeof(arr[0]);
    bubbleSort(arr, n);
    printf("Bubble Sorted: "); printArray(arr, n);
    return 0;
}
```"""
    },
    {
        "id": "c_005",
        "topic": "C structures structs",
        "language": "c",
        "content": """Structures in C:
```c
#include <stdio.h>
#include <string.h>

// Define struct
struct Student {
    char name[50];
    int age;
    float gpa;
};

// Struct with functions (pseudo-OOP)
typedef struct {
    int x, y;
} Point;

double distance(Point a, Point b) {
    int dx = a.x - b.x, dy = a.y - b.y;
    return __builtin_sqrt(dx*dx + dy*dy);
}

// Nested struct
struct Date {
    int day, month, year;
};

struct Employee {
    char name[50];
    float salary;
    struct Date joinDate;
};

int main() {
    struct Student s1;
    strcpy(s1.name, "Alice");
    s1.age = 20;
    s1.gpa = 3.9;
    printf("Name: %s, Age: %d, GPA: %.1f\\n", s1.name, s1.age, s1.gpa);

    // Array of structs
    struct Student students[3] = {
        {"Bob", 21, 3.7},
        {"Carol", 22, 3.5},
        {"Dave", 20, 3.8}
    };

    for (int i = 0; i < 3; i++)
        printf("%s: %.1f\\n", students[i].name, students[i].gpa);

    // Pointer to struct
    struct Student *ptr = &s1;
    printf("Via pointer: %s\\n", ptr->name);  // -> notation

    return 0;
}
```"""
    },
    {
        "id": "c_006",
        "topic": "C memory allocation malloc calloc realloc free",
        "language": "c",
        "content": """Dynamic memory allocation in C:
```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main() {
    // malloc — allocates raw memory (uninitialized)
    int *arr = (int*)malloc(5 * sizeof(int));
    if (arr == NULL) { printf("Memory error!\\n"); return 1; }
    for (int i = 0; i < 5; i++) arr[i] = i * 10;

    // calloc — allocates and zeros memory
    int *zeros = (int*)calloc(5, sizeof(int));

    // realloc — resize allocation
    arr = (int*)realloc(arr, 10 * sizeof(int));
    for (int i = 5; i < 10; i++) arr[i] = i * 10;

    printf("Array: ");
    for (int i = 0; i < 10; i++) printf("%d ", arr[i]);
    printf("\\n");

    // Dynamic string
    char *str = (char*)malloc(100 * sizeof(char));
    strcpy(str, "Hello, dynamic memory!");
    printf("%s\\n", str);

    // Always free!
    free(arr);
    free(zeros);
    free(str);

    return 0;
}
```"""
    },

    # ============================================================
    # C++ — FUNDAMENTALS
    # ============================================================
    {
        "id": "cpp_001",
        "topic": "What is C++",
        "language": "cpp",
        "content": """C++ is a general-purpose, compiled, object-oriented programming language created by Bjarne Stroustrup in 1985 as an extension of C.
Key features:
- Superset of C (all valid C code is valid C++)
- Object-oriented: classes, inheritance, polymorphism
- Generic programming: templates
- STL (Standard Template Library): vector, map, set, queue, etc.
- Manual + RAII memory management; smart pointers (C++11)
- Extremely fast execution
- Used in: game engines (Unreal), OS, browsers, financial systems, embedded systems

Example:
```cpp
#include <iostream>
#include <string>
using namespace std;

int main() {
    cout << "Hello, World!" << endl;
    
    int x = 10;
    string name = "Alice";
    double pi = 3.14;
    bool valid = true;
    
    if (x > 5) {
        cout << "Greater" << endl;
    }
    
    return 0;
}
```"""
    },
    {
        "id": "cpp_002",
        "topic": "C++ classes OOP inheritance polymorphism",
        "language": "cpp",
        "content": """C++ OOP — Classes and Inheritance:
```cpp
#include <iostream>
#include <string>
#include <cmath>
using namespace std;

// Base class (Abstract)
class Shape {
public:
    string color;
    Shape(string c) : color(c) {}
    virtual double area() const = 0;    // pure virtual
    virtual void display() const {
        cout << color << " shape, area = " << area() << endl;
    }
    virtual ~Shape() {}  // virtual destructor
};

// Derived class
class Circle : public Shape {
    double radius;
public:
    Circle(double r, string c) : Shape(c), radius(r) {}
    double area() const override { return M_PI * radius * radius; }
};

class Rectangle : public Shape {
    double width, height;
public:
    Rectangle(double w, double h, string c) : Shape(c), width(w), height(h) {}
    double area() const override { return width * height; }
};

// Encapsulation
class BankAccount {
    double balance;
public:
    BankAccount(double b = 0) : balance(b) {}
    void deposit(double amount) { if(amount > 0) balance += amount; }
    void withdraw(double amount) { if(amount <= balance) balance -= amount; }
    double getBalance() const { return balance; }
};

// Template function
template<typename T>
T maxval(T a, T b) { return a > b ? a : b; }

int main() {
    Shape* shapes[] = { new Circle(5, "red"), new Rectangle(4, 6, "blue") };
    for (auto s : shapes) { s->display(); delete s; }

    BankAccount acc(1000);
    acc.deposit(500);
    acc.withdraw(200);
    cout << "Balance: " << acc.getBalance() << endl;

    cout << maxval(10, 20) << endl;
    cout << maxval(3.14, 2.71) << endl;
    return 0;
}
```"""
    },
    {
        "id": "cpp_003",
        "topic": "C++ linked list add two linked lists",
        "language": "cpp",
        "content": """C++ program to add two linked lists:
```cpp
#include <iostream>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node(int d) : data(d), next(nullptr) {}
};

class LinkedList {
public:
    Node* head;
    LinkedList() : head(nullptr) {}

    void append(int data) {
        Node* newNode = new Node(data);
        if (!head) { head = newNode; return; }
        Node* curr = head;
        while (curr->next) curr = curr->next;
        curr->next = newNode;
    }

    void print() {
        Node* curr = head;
        while (curr) {
            cout << curr->data;
            if (curr->next) cout << " -> ";
            curr = curr->next;
        }
        cout << endl;
    }

    ~LinkedList() {
        while (head) {
            Node* temp = head;
            head = head->next;
            delete temp;
        }
    }
};

// Add two linked lists as numbers (digit by digit)
LinkedList* addTwoLists(LinkedList* l1, LinkedList* l2) {
    LinkedList* result = new LinkedList();
    Node* p = l1->head;
    Node* q = l2->head;
    int carry = 0;

    while (p || q || carry) {
        int sum = carry;
        if (p) { sum += p->data; p = p->next; }
        if (q) { sum += q->data; q = q->next; }
        carry = sum / 10;
        result->append(sum % 10);
    }
    return result;
}

// Concatenate two lists
LinkedList* concatenate(LinkedList* l1, LinkedList* l2) {
    LinkedList* result = new LinkedList();
    Node* curr = l1->head;
    while (curr) { result->append(curr->data); curr = curr->next; }
    curr = l2->head;
    while (curr) { result->append(curr->data); curr = curr->next; }
    return result;
}

int main() {
    LinkedList* l1 = new LinkedList();
    l1->append(3); l1->append(2); l1->append(1);  // 123

    LinkedList* l2 = new LinkedList();
    l2->append(4); l2->append(5);                  // 45

    cout << "List 1: "; l1->print();
    cout << "List 2: "; l2->print();

    LinkedList* sum = addTwoLists(l1, l2);
    cout << "Sum:    "; sum->print();   // 7->7->1 (168)

    LinkedList* merged = concatenate(l1, l2);
    cout << "Merged: "; merged->print();

    delete l1; delete l2; delete sum; delete merged;
    return 0;
}
```"""
    },
    {
        "id": "cpp_004",
        "topic": "C++ STL vector map set queue stack",
        "language": "cpp",
        "content": """C++ STL containers:
```cpp
#include <iostream>
#include <vector>
#include <map>
#include <set>
#include <queue>
#include <stack>
#include <algorithm>
using namespace std;

int main() {
    // Vector (dynamic array)
    vector<int> v = {5, 3, 1, 4, 2};
    v.push_back(6);
    sort(v.begin(), v.end());
    for (int x : v) cout << x << " ";
    cout << endl;

    // Map (key-value, ordered)
    map<string, int> scores;
    scores["Alice"] = 95;
    scores["Bob"] = 87;
    for (auto& [name, score] : scores)
        cout << name << ": " << score << endl;

    // Unordered map (hash map, faster)
    unordered_map<string, int> freq;
    string words[] = {"apple", "banana", "apple", "cherry", "banana", "apple"};
    for (auto& w : words) freq[w]++;
    for (auto& [w, c] : freq) cout << w << ": " << c << endl;

    // Set (unique sorted elements)
    set<int> s = {3, 1, 4, 1, 5, 9, 2, 6};  // duplicates removed
    s.insert(7);
    for (int x : s) cout << x << " ";

    // Queue (FIFO)
    queue<int> q;
    q.push(1); q.push(2); q.push(3);
    while (!q.empty()) { cout << q.front(); q.pop(); cout << " "; }

    // Stack (LIFO)
    stack<int> stk;
    stk.push(1); stk.push(2); stk.push(3);
    while (!stk.empty()) { cout << stk.top(); stk.pop(); cout << " "; }

    // Priority queue (max-heap)
    priority_queue<int> pq;
    pq.push(3); pq.push(1); pq.push(4); pq.push(1);
    while (!pq.empty()) { cout << pq.top(); pq.pop(); cout << " "; }  // 4 3 1 1

    return 0;
}
```"""
    },
    {
        "id": "cpp_005",
        "topic": "C++ sorting algorithms bubble sort merge sort",
        "language": "cpp",
        "content": """Sorting in C++:
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

// Bubble Sort
void bubbleSort(vector<int>& arr) {
    int n = arr.size();
    for (int i = 0; i < n-1; i++)
        for (int j = 0; j < n-i-1; j++)
            if (arr[j] > arr[j+1]) swap(arr[j], arr[j+1]);
}

// Merge Sort
void merge(vector<int>& arr, int l, int m, int r) {
    vector<int> left(arr.begin()+l, arr.begin()+m+1);
    vector<int> right(arr.begin()+m+1, arr.begin()+r+1);
    int i=0, j=0, k=l;
    while (i<left.size() && j<right.size())
        arr[k++] = left[i]<=right[j] ? left[i++] : right[j++];
    while (i<left.size()) arr[k++] = left[i++];
    while (j<right.size()) arr[k++] = right[j++];
}

void mergeSort(vector<int>& arr, int l, int r) {
    if (l < r) {
        int m = (l+r)/2;
        mergeSort(arr, l, m);
        mergeSort(arr, m+1, r);
        merge(arr, l, m, r);
    }
}

int main() {
    vector<int> v = {64, 34, 25, 12, 22, 11, 90};
    bubbleSort(v);
    for (int x : v) cout << x << " ";
    cout << endl;

    // STL sort
    sort(v.begin(), v.end());            // ascending
    sort(v.begin(), v.end(), greater<int>());  // descending
    return 0;
}
```"""
    },

    # ============================================================
    # ALGORITHMS — GENERAL
    # ============================================================
    {
        "id": "algo_001",
        "topic": "binary search algorithm",
        "language": "general",
        "content": """Binary Search implementation in multiple languages:

Python:
```python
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
```

C:
```c
int binarySearch(int arr[], int n, int target) {
    int left = 0, right = n - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (arr[mid] == target) return mid;
        if (arr[mid] < target) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}
```

Java:
```java
static int binarySearch(int[] arr, int target) {
    int left = 0, right = arr.length - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (arr[mid] == target) return mid;
        if (arr[mid] < target) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}
```"""
    },
    {
        "id": "algo_002",
        "topic": "stack queue implementation data structure",
        "language": "general",
        "content": """Stack and Queue implementations:

Python Stack:
```python
class Stack:
    def __init__(self):
        self.items = []
    def push(self, item): self.items.append(item)
    def pop(self): return self.items.pop() if self.items else None
    def peek(self): return self.items[-1] if self.items else None
    def is_empty(self): return len(self.items) == 0
    def size(self): return len(self.items)
```

Python Queue:
```python
from collections import deque
class Queue:
    def __init__(self):
        self.items = deque()
    def enqueue(self, item): self.items.append(item)
    def dequeue(self): return self.items.popleft() if self.items else None
    def is_empty(self): return len(self.items) == 0
    def size(self): return len(self.items)
```

C Stack:
```c
#define MAX 100
struct Stack { int arr[MAX]; int top; };
void push(struct Stack* s, int x) { s->arr[++s->top] = x; }
int pop(struct Stack* s) { return s->arr[s->top--]; }
```"""
    },
    {
        "id": "algo_003",
        "topic": "binary tree BST traversal inorder preorder postorder",
        "language": "general",
        "content": """Binary Search Tree implementation and traversals:

Python:
```python
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

class BST:
    def __init__(self): self.root = None

    def insert(self, val):
        def _insert(node, v):
            if not node: return TreeNode(v)
            if v < node.val: node.left = _insert(node.left, v)
            elif v > node.val: node.right = _insert(node.right, v)
            return node
        self.root = _insert(self.root, val)

    def inorder(self, node=None):     # Sorted order
        if node is None: node = self.root
        result = []
        def _in(n):
            if n:
                _in(n.left)
                result.append(n.val)
                _in(n.right)
        _in(node)
        return result

    def search(self, val):
        node = self.root
        while node:
            if val == node.val: return True
            node = node.left if val < node.val else node.right
        return False
```"""
    },
    {
        "id": "algo_004",
        "topic": "dynamic programming fibonacci knapsack longest common subsequence",
        "language": "general",
        "content": """Dynamic Programming examples:

Python - Fibonacci DP:
```python
def fib_dp(n):
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]
```

Python - 0/1 Knapsack:
```python
def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0]*(capacity+1) for _ in range(n+1)]
    for i in range(1, n+1):
        for w in range(capacity+1):
            dp[i][w] = dp[i-1][w]
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i][w], values[i-1] + dp[i-1][w-weights[i-1]])
    return dp[n][capacity]
```

Python - Longest Common Subsequence:
```python
def lcs(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(1, m+1):
        for j in range(1, n+1):
            if s1[i-1] == s2[j-1]: dp[i][j] = dp[i-1][j-1] + 1
            else: dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]
```"""
    },
    {
        "id": "general_001",
        "topic": "What is object oriented programming OOP",
        "language": "general",
        "content": """Object-Oriented Programming (OOP) is a programming paradigm based on the concept of "objects" that contain data (attributes) and behavior (methods).

Four pillars of OOP:

1. **Encapsulation** — Bundling data and methods together; hiding internal details (private fields)
   - Python: `self.__private`, getter/setter
   - Java: `private` fields + `public` getters
   - C++: `class` with `private:` access specifier

2. **Inheritance** — A class (child) derives from another class (parent), inheriting its properties
   - Python: `class Dog(Animal):`
   - Java: `class Dog extends Animal`  
   - C++: `class Dog : public Animal`

3. **Polymorphism** — Same interface, different implementations
   - Method overriding: child redefines parent's method
   - Method overloading: same name, different params (Java/C++)
   - Runtime polymorphism via virtual functions (C++) / @Override (Java)

4. **Abstraction** — Hiding implementation details; showing only essential features
   - Abstract classes, interfaces
   - Python: `from abc import ABC, abstractmethod`
   - Java: `abstract class` and `interface`
   - C++: pure virtual functions `virtual void f() = 0;`"""
    },
    {
        "id": "general_002",
        "topic": "What is recursion",
        "language": "general",
        "content": """Recursion is a technique where a function calls itself to solve a smaller subproblem.

Rules for recursion:
1. Base case: condition to stop recursion (prevents infinite loop)
2. Recursive case: function calls itself with a smaller input

Examples:

Python:
```python
# Factorial
def factorial(n):
    if n <= 1: return 1          # base case
    return n * factorial(n - 1)  # recursive case

# Tower of Hanoi
def hanoi(n, source, target, auxiliary):
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    hanoi(n-1, source, auxiliary, target)
    print(f"Move disk {n} from {source} to {target}")
    hanoi(n-1, auxiliary, target, source)
```

C:
```c
int factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
}
```

Common recursive problems: Fibonacci, factorial, Tower of Hanoi, tree traversals, merge sort, quick sort, binary search (recursive version)"""
    },
]


def get_all_documents():
    """Return all documents for building the RAG index."""
    return KNOWLEDGE_BASE
