# Python Training Journey

![Learning journey](./assets/learning-journey.svg)

> A simple collection of Python practice programs, mini exercises, and data structure implementations completed during training.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Beginner](https://img.shields.io/badge/Level-Beginner_to_Data_Structures-22c55e?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Learning_in_progress-f59e0b?style=for-the-badge)

---

## Learning Map

```mermaid
flowchart LR
    A[Python Basics] --> B[Collections]
    B --> C[Loops & Functions]
    C --> D[Object-Oriented Python]
    D --> E[Linked Lists]
    E --> F[Queues]
    F --> G[Trees]
```

---

## Day-wise Summary

| Day | Topic | What was practiced |
|---:|---|---|
| [Day 1](./Day1/) | Python basics | Input/output, variables, data types, arithmetic operations, comments, and a calculator |
| [Day 2](./Day2/) | Conditions and strings | String operations, slicing, grades, traffic lights, login checks, dictionaries, and ticket price calculations |
| [Day 3](./Day3/) | Collections and utilities | Lists, tuples, dictionaries, sets, string methods, searching, sorting, slicing, and removing duplicates |
| [Day 4](./Day4/) | Loops and functions | Factorials, prime numbers, HCF/LCM, multiplication tables, file handling, and function types |
| Day 5 | _Not available in this repository_ | — |
| [Day 6](./Day6/) | Classes and objects | Constructors, `self`, methods, attributes, class basics, and object creation |
| Days 7–8 | _Not available in this repository_ | — |
| [Day 9](./Day9/) | Singly linked list | Node structure, append, head/tail references, insertion, deletion, and list traversal |
| Day 10 | _Not available in this repository_ | — |
| [Day 11](./Day11/) | Queues | Simple queue and circular queue operations: enqueue, dequeue, peek, size, overflow, and underflow |
| [Day 12](./Day12/) | Trees | Tree terminology, tree types, traversal techniques, and a perfect-number exercise |

---

## Important Concepts

### 1. Python Foundations

- User input and output
- Variables and common data types
- Operators and arithmetic
- Conditional statements
- String concatenation and slicing

### 2. Collections

- `list` for ordered and changeable values
- `tuple` for ordered and immutable values
- `dict` for key-value data
- `set` for unique values

### 3. Reusable Code

- Functions with and without parameters
- Functions with and without return values
- Lambda, filter, built-in modules, and file handling
- Loops and problem-solving patterns

### 4. Object-Oriented Programming

- Classes and objects
- Constructors
- The `self` reference
- Instance variables and methods

### 5. Data Structures

```text
Singly Linked List:  HEAD -> [10] -> [20] -> [30] -> NULL

Simple Queue:        FRONT -> [10][20][30] -> REAR

Circular Queue:      [10][20][30][40] reused in a circular memory layout

Tree:                      10
                          /  \
                        5      15
                       / \
                      2   7
```

---

## Highlights

- ✅ Practice problems for palindrome, prime, factorial, HCF/LCM, and perfect numbers
- ✅ List, tuple, dictionary, set, and string exercises
- ✅ Ticket-price and grading examples
- ✅ Class and object demonstrations
- ✅ Singly linked list insertion and deletion
- ✅ Simple and circular queue implementations
- ✅ Tree terminology and traversal notes

---

## Repository Structure

```text
Training/
├── assets/
│   └── learning-journey.svg
├── Day1/
├── Day2/
├── Day3/
├── Day4/
├── Day6/
├── Day9/
├── Day11/
├── Day12/
└── README.md
```

---

## How to Run

1. Make sure Python is installed.
2. Open a terminal in the repository.
3. Run any exercise:

```bash
python "Day1/Calculator.py"
python "Day12/perfectNum.py"
```

---

<div align="center">

**Learning Python one concept at a time.**

</div>
