"""Python scripts extracted from chapitre10.tex
Chapter 10: Advanced Algorithms & Data Structures
"""

###############################################################################
# Script 10.1
# Simple recursive function
# Source label: lst:open_doll
###############################################################################
def open_doll(doll_number):
    if doll_number == 1:
        print("Found the smallest doll!")
    else:
        print(f"Doll {doll_number} opened...")
        open_doll(doll_number - 1)

# Usage example
open_doll(5)


###############################################################################
# Script 10.2
# Recursive countdown
# Source label: lst:countdown
###############################################################################
def countdown(n):
    if n <= 0:
        print("Blast off!")
    else:
        print(n)
        countdown(n - 1)

# Usage example
countdown(5)


###############################################################################
# Script 10.3
# Illustration of the recursive call stack
# Source label: lst:stack_example
###############################################################################
def stack_example(n):
    if n == 0:
        return
    print(f"Entering level {n}")
    stack_example(n - 1)
    print(f"Leaving level {n}")

# Usage example
stack_example(5)


###############################################################################
# Script 10.4
# Recursive computation of a factorial
# Source label: lst:factorial_recursive
###############################################################################
def factorial(n):
    if n <= 1:  # Base case: 0! = 1 and 1! = 1
        return 1
    else:  # Recursive case
        return n * factorial(n - 1)


###############################################################################
# Script 10.5
# Naive recursive implementation of the Fibonacci sequence
# Source label: lst:fibonacci
###############################################################################
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


###############################################################################
# Script 10.6
# Example of infinite recursion
# Source label: lst:infinite_recursion
###############################################################################
def infinite_recursion(n):
    print(f"Level {n}")
    infinite_recursion(n + 1)

# WARNING: This will cause a runtime error.
# infinite_recursion(1)


###############################################################################
# Script 10.7
# Optimized Fibonacci sequence with memoization
# Source label: lst:fibonacci_memo
###############################################################################
def fibonacci_memo(n, memo=None):
    # Create the dictionary when the function is called for the first time
    if memo is None:
        memo = {}

    # Return the stored result if it has already been computed
    if n in memo:
        return memo[n]

    # Base case
    if n <= 1:
        return n

    # Compute, store, and return the result
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]


###############################################################################
# Script 10.8
# Factorial computation using tail recursion
# Source label: lst:factorial_tail_recursive
###############################################################################
def factorial_tail_recursive(n, accumulator=1):
    # Base case
    if n <= 1:
        return accumulator

    # Tail-recursive call
    return factorial_tail_recursive(n - 1, n * accumulator)


###############################################################################
# Script 10.9
# Recursive binary search algorithm
# Source label: lst:recursive_binary_search
###############################################################################
def recursive_binary_search(arr, x, low, high):
    if high >= low:
        mid = (high + low) // 2

        # Check whether the middle element is the target
        if arr[mid] == x:
            return mid

        # Search in the left half
        elif arr[mid] > x:
            return recursive_binary_search(arr, x, low, mid - 1)

        # Search in the right half
        else:
            return recursive_binary_search(arr, x, mid + 1, high)

    # The element is not present in the list
    return -1


# Usage example
arr = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
target = 9
result = recursive_binary_search(arr, target, 0, len(arr) - 1)
print(f"Element found at index: {result}")  # Element found at index: 4


###############################################################################
# Script 10.10
# Merge Sort algorithm
# Source label: lst:merge_sort
###############################################################################
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        # Recursively sort both halves
        merge_sort(L)
        merge_sort(R)

        # Merge the two sorted halves into arr
        i = j = k = 0

        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        # Copy the remaining elements of L, if any
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        # Copy the remaining elements of R, if any
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1


# Usage example
arr = [64, 34, 25, 31, 19, 76, 12, 22, 11, 5]
merge_sort(arr)
print("Sorted array is:", arr)  # Sorted array is: [5, 11, 12, 19, 22, 25, 31, 34, 64, 76]


###############################################################################
# Script 10.11
# Quick Sort algorithm
# Source label: lst:quick_sort
###############################################################################
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]  # Use the first element as the pivot
    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]

    return quick_sort(left) + [pivot] + quick_sort(right)


# Usage example
arr = [90, 64, 20, 250, 34, 25, 12, 22, 11, 90]
print("Sorted array is:", quick_sort(arr))
# Sorted array is: [11, 12, 20, 22, 25, 34, 64, 90, 90, 250]


###############################################################################
# Script 10.12
# Simple tree node representation
# Source label: lst:tree_node
###############################################################################
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.children = []


###############################################################################
# Script 10.13
# Binary tree node
# Source label: lst:binary_tree_node
###############################################################################
class BinaryTreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


###############################################################################
# Script 10.14
# Insertion into a binary search tree
# Source label: lst:bst_insert
###############################################################################
class BSTNode(BinaryTreeNode):
    def insert(self, value):
        if value < self.data:
            if self.left is None:
                self.left = BSTNode(value)
            else:
                self.left.insert(value)
        elif value > self.data:
            if self.right is None:
                self.right = BSTNode(value)
            else:
                self.right.insert(value)
        else:
            # Duplicate values are ignored in this introductory implementation.
            return


###############################################################################
# Script 10.15
# In-order traversal of a binary tree
# Source label: lst:inorder_traversal
###############################################################################
def inorder(node):
    if node is not None:
        inorder(node.left)
        print(node.data)
        inorder(node.right)


###############################################################################
# Script 10.16
# Pre-order traversal of a binary tree
# Source label: lst:preorder_traversal
###############################################################################
def preorder(node):
    if node is not None:
        print(node.data)
        preorder(node.left)
        preorder(node.right)


###############################################################################
# Script 10.17
# Post-order traversal of a binary tree
# Source label: lst:postorder_traversal
###############################################################################
def postorder(node):
    if node is not None:
        postorder(node.left)
        postorder(node.right)
        print(node.data)


###############################################################################
# Script 10.18
# Simple graph representation using adjacency lists
# Source label: lst:graph_class
###############################################################################
class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [[] for _ in range(vertices)]

    def add_edge(self, src, dest):
        self.graph[src].append(dest)  # Directed edge

        # For an undirected graph, also add:
        # self.graph[dest].append(src)


###############################################################################
# Script 10.19
# Depth First Search implemented in Python
# Source label: lst:dfs
###############################################################################
def dfs(graph, node, visited):
    if node not in visited:
        print(node)
        visited.add(node)

        for neighbor in graph[node]:
            dfs(graph, neighbor, visited)

    return visited


graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['E'],
    'E': ['D']
}

visited = set()
dfs(graph, 'A', visited)


###############################################################################
# Script 10.20
# Breadth First Search implemented in Python
# Source label: lst:bfs
###############################################################################
from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])

    while queue:
        vertex = queue.popleft()
        print(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return visited


graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['E'],
    'E': ['D']
}

bfs(graph, 'A')


###############################################################################
# Script 10.21
# Dijkstra's algorithm implemented in Python
# Source label: lst:dijkstra
###############################################################################
import heapq

def dijkstra(graph, start):
    shortest_path = {vertex: float('infinity') for vertex in graph}
    shortest_path[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > shortest_path[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight

            if distance < shortest_path[neighbor]:
                shortest_path[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return shortest_path


graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

print(dijkstra(graph, 'A'))


###############################################################################
# Script 10.22
# Simple illustration of hashing
# Source label: lst:simple_hash_example
###############################################################################
# A simple hash function for string keys
def simple_hash(key):
    return len(key) % 10


# Create a hash table with 10 slots
hash_table = [None] * 10

# Store data associated with the key "apple"
key = "apple"
index = simple_hash(key)
hash_table[index] = "A delicious fruit"

# Retrieve the data using the same key
print(hash_table[simple_hash(key)])  # A delicious fruit


###############################################################################
# Script 10.23
# Hash table with chaining
# Source label: lst:hash_table_chaining
###############################################################################
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def insert(self, key, value):
        index = sum(ord(char) for char in key) % self.size
        bucket = self.table[index]

        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))


###############################################################################
# Script 10.24
# Hash table with linear probing
# Source label: lst:hash_table_linear_probing
###############################################################################
class HashTable:
    def __init__(self, size):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size

    def insert(self, key, value):
        index = sum(ord(char) for char in key) % self.size

        while self.keys[index] is not None and self.keys[index] != key:
            index = (index + 1) % self.size

        self.keys[index] = key
        self.values[index] = value


###############################################################################
# Script 10.25
# Rehashing in a hash table with linear probing
# Source label: lst:rehashing_hash_table
###############################################################################
class HashTable:
    def __init__(self, size):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size
        self.entries = 0

    def _hash(self, key, size=None):
        if size is None:
            size = self.size
        return sum(ord(char) for char in key) % size

    def _resize(self):
        old_keys = self.keys
        old_values = self.values

        self.size *= 2
        self.keys = [None] * self.size
        self.values = [None] * self.size
        self.entries = 0

        for i in range(len(old_keys)):
            if old_keys[i] is not None:
                self.insert(old_keys[i], old_values[i])

    def insert(self, key, value):
        if self.entries / self.size > 0.7:
            self._resize()

        index = self._hash(key)

        while self.keys[index] is not None and self.keys[index] != key:
            index = (index + 1) % self.size

        if self.keys[index] is None:
            self.entries += 1

        self.keys[index] = key
        self.values[index] = value

