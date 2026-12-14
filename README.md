# Design and Analysis of Algorithms (Assignments)

This repository contains my solutions for the assignments of the **Design and Analysis of Algorithms** course (Fall 2024). The assignments combine theoretical analysis (recurrences, Master Theorem, proofs of optimal substructure) with Python implementations of classic algorithms: sorting, dynamic programming and graph search.

The assignments were written in **LaTeX** and received an average grade of **10/10**. Both the reports (PDF) and the Python code are available in this repository.

### 📂 Repository Structure

| Folder | Contents |
| --- | --- |
| `1st_assignment/` | Report + code for sorting algorithms and their timing comparison |
| `2nd_assignment/` | Report + code for dynamic programming problems (coin change, LCS / non-crossing segments) |
| `3rd_assignment/` | Code for graph algorithms (DFS, BFS / knight's shortest path) |

### 1️⃣ Assignment 1: Sorting Algorithms & Recurrences

* **Implementation:** Merge Sort, Heapsort and Insertion Sort (in ascending and descending order), built on top of a custom array-sequence class (`Array_Seq`).
* **Experimental comparison:** Each algorithm was timed on random lists of **100 to 6,400 elements** (averaged over 5 runs).
* **Recurrence analysis:** Solving `T(n) = 4T(n/2) + cn` with a recursion tree and the substitution method, and confirming the result `Θ(n²)` with the Master Theorem.
* **Master Theorem:** Checking whether the theorem applies to several recurrences (e.g. `2T(n/2) + n³`, `7T(n/3) + n²`, `3T(n/2) + n lg n`) and explaining the case where it doesn't (`2T(n/2) + n/lg n`).

### 2️⃣ Assignment 2: Dynamic Programming

* **0/1 Knapsack:** Proof (by contradiction) that the problem has optimal substructure, using `F(k, w) = max{F(k−1, w), F(k−1, w−w_k) + v_k}`.
* **Coin Change (minimum number of coins):** A bottom-up DP algorithm for `N(k) = min{N(k − v_i) + 1}`, with a proof of optimality. The code asks for an amount in euros and uses a random set of euro-cent coins.
* **Non-crossing line segments:** Proof that finding the maximum number of non-crossing segments between points on the lines `y = 1` and `y = −1` is equivalent to finding the **Longest Common Subsequence (LCS)**, plus an LCS-based implementation.

### 3️⃣ Assignment 3: Graph Algorithms

* **Depth-First Search (DFS):** An iterative (stack-based) DFS on a directed graph, converting an adjacency list to an adjacency matrix and printing the discovery/finish times of every vertex.
* **Breadth-First Search (BFS):** Solving the **knight's minimum-moves problem** on an 8×8 chessboard. The user gives a start and a target square and the program prints the minimum number of moves and the path.

### 🛠️ Technologies Used

* **Python 3.x**
* **NumPy:** For arrays, random input generation and DP tables.
* **time / random / math:** For timing experiments and random test cases.
* **LaTeX:** For writing the reports.

### 📊 Key Findings

* For small lists, Insertion Sort and Heapsort were faster than Merge Sort.
* As the input grew, **Insertion Sort became the slowest** (≈3.3 s for 6,400 elements), as expected from its `Θ(n²)` running time.
* **Heapsort was by far the fastest** in this implementation (≈0.06 s for 6,400 elements), while Merge Sort needed ≈2.2 s, mostly because of the overhead of the custom array class. Both are `Θ(n lg n)`.

### ▶️ How to Run

```bash
pip install numpy
python "1st_assignment/1st Assignment DAA Fall 2024 Code.py"
python "3rd_assignment/3rd Assignment DAA Fall 2024 Code Ex.2 .py"   # asks for start/end squares, e.g. (0, 0) and (7, 7)
```
