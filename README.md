# MSCS532 Assignment 3: Understanding Algorithm Efficiency and Scalability

## Overview

This project explores the efficiency and scalability of two important algorithms and data structures:

1. Randomized Quicksort
2. Hash Table with Chaining

The assignment includes theoretical analysis, Python implementations, and empirical performance comparisons using different input distributions.

---

## Project Files

```text
MSCS532_Assignment3
│
├── quicksort.py
├── comparison.py
├── hash_table.py
├── README.md
└── Assignment3_Report.docx
```

### File Descriptions

* **quicksort.py** – Implementation of Randomized Quicksort and Deterministic Quicksort.
* **comparison.py** – Experimental comparison of both sorting algorithms using different array types and sizes.
* **hash_table.py** – Hash table implementation using chaining for collision resolution.
* **Assignment3_Report.docx** – Report containing theoretical analysis, experimental results, and discussion.

---

## Requirements

* Python 3.x
* Visual Studio Code (recommended)

Verify Python installation:

```bash
python --version
```

---

## Running the Programs

### 1. Test Quicksort Implementations

Run:

```bash
python quicksort.py
```

Example Output:

```text
Original Array:
[9, 3, 7, 1, 5, 8, 2]

Randomized Quicksort Result:
[1, 2, 3, 5, 7, 8, 9]

Deterministic Quicksort Result:
[1, 2, 3, 5, 7, 8, 9]
```

---

### 2. Run Performance Comparison

Run:

```bash
python comparison.py
```

The program compares Randomized Quicksort and Deterministic Quicksort using:

* Random arrays
* Sorted arrays
* Reverse-sorted arrays
* Arrays with repeated values

Example Output:

```text
ARRAY SIZE: 100

Random            Randomized: 0.000178 sec | Deterministic: 0.000118 sec
Sorted            Randomized: 0.000172 sec | Deterministic: 0.000344 sec
Reverse Sorted    Randomized: 0.000175 sec | Deterministic: 0.000498 sec
Repeated          Randomized: 0.000835 sec | Deterministic: 0.000277 sec
```

---

### 3. Test Hash Table Operations

Run:

```bash
python hash_table.py
```

Example Output:

```text
Inserting records...

Hash Table Contents:
Bucket 0: [['Alice', 90]]

Searching for Alice:
90

Deleting Bob...

Updated Hash Table:
Bucket 0: [['Alice', 90]]
```

---

## Experimental Findings

The experimental results showed that:

* Both algorithms perform efficiently on random input data.
* Randomized Quicksort performs better on sorted and reverse-sorted arrays.
* Deterministic Quicksort experiences performance degradation when partitions become highly unbalanced.
* Arrays containing repeated values negatively impact both implementations.
* Randomized pivot selection reduces the likelihood of worst-case behavior.

---

## Hash Table Analysis

The hash table uses chaining to resolve collisions.

Supported operations:

* Insert
* Search
* Delete

Under simple uniform hashing, the expected running time for these operations is O(1 + α), where α represents the load factor.

A lower load factor improves performance by reducing collisions and shortening bucket lengths.

---

## Conclusion

This project demonstrates the importance of algorithm selection and performance analysis. Randomized Quicksort provides more consistent performance across different input distributions than Deterministic Quicksort. The hash table implementation illustrates how chaining effectively resolves collisions while maintaining efficient average-case performance. Theoretical analysis and empirical testing confirm the scalability characteristics of both implementations.
