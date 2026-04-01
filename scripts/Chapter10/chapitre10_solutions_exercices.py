"""Python solutions extracted from chapitre10.tex
Chapter 10: Advanced Algorithms & Data Structures
Exercises 10.1 to 10.15
"""

###############################################################################
# Exercise 10.1
# Recursive computation of the nth Fibonacci number
# Source label: lst:solution_recursive_fibonacci
###############################################################################
def fibonacci(n):
    # Base cases: the first two Fibonacci numbers are 0 and 1
    if n <= 1:
        return n

    # Recursive case: each term is the sum of the two preceding ones
    return fibonacci(n - 1) + fibonacci(n - 2)


# Example usage
print(fibonacci(5))  # 5


###############################################################################
# Exercise 10.2
# Recursive test for a palindrome
# Source label: lst:solution_recursive_palindrome
###############################################################################
def is_palindrome(s):
    # Base case: an empty string or a single character is a palindrome
    if len(s) <= 1:
        return True

    # If the first and last characters differ, the string is not a palindrome
    if s[0] != s[-1]:
        return False

    # Recursive case: test the substring without the first and last characters
    return is_palindrome(s[1:-1])


# Example usage
print(is_palindrome("racecar"))  # True


###############################################################################
# Exercise 10.3
# Recursive computation of the greatest common divisor
# Source label: lst:solution_recursive_gcd
###############################################################################
def gcd(a, b):
    # Base case: if b is zero, the GCD is a
    if b == 0:
        return a

    # Recursive case: apply Euclid's algorithm
    return gcd(b, a % b)


# Example usage
print(gcd(56, 98))  # 14


###############################################################################
# Exercise 10.4
# Recursive computation of a factorial
# Source label: lst:solution_recursive_factorial
###############################################################################
def factorial(n):
    # Base case: 0! is equal to 1
    if n == 0:
        return 1

    # Recursive case: n! = n * (n - 1)!
    return n * factorial(n - 1)


# Example usage
print(factorial(5))  # 120


###############################################################################
# Exercise 10.5
# Merge Sort implementation
# Source label: lst:solution_merge_sort
###############################################################################
def merge_sort(arr):
    # Base case: a list of length 0 or 1 is already sorted
    if len(arr) <= 1:
        return arr

    # Divide the list into two halves
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Merge the two sorted halves
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    # Compare the elements of both lists and append the smaller one
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append the remaining elements, if any
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# Example usage
print(merge_sort([38, 27, 43, 3, 9, 82, 10]))  # [3, 9, 10, 27, 38, 43, 82]


###############################################################################
# Exercise 10.6
# Finding a peak element with Divide and Conquer
# Source label: lst:solution_peak_element
###############################################################################
def find_peak(arr):
    return peak_util(arr, 0, len(arr) - 1)

def peak_util(arr, low, high):
    mid = (low + high) // 2

    # Check whether the middle element is a peak
    if (mid == 0 or arr[mid - 1] <= arr[mid]) and \
       (mid == len(arr) - 1 or arr[mid + 1] <= arr[mid]):
        return mid

    # If the left neighbor is greater, a peak must exist in the left half
    if mid > 0 and arr[mid - 1] > arr[mid]:
        return peak_util(arr, low, mid - 1)

    # Otherwise, search in the right half
    return peak_util(arr, mid + 1, high)


# Example usage
print(find_peak([5, 10, 20, 15]))  # 2


###############################################################################
# Exercise 10.7
# Finding the majority element with Divide and Conquer
# Source label: lst:solution_majority_element
###############################################################################
def majority_element(nums):
    if not nums:
        return None

    candidate = majority_element_rec(nums, 0, len(nums) - 1)

    # Verify that the candidate is truly a majority element
    if nums.count(candidate) > len(nums) // 2:
        return candidate
    return None


def majority_element_rec(nums, low, high):
    # Base case: a list with one element has that element as majority candidate
    if low == high:
        return nums[low]

    # Divide the list into two halves
    mid = (low + high) // 2
    left = majority_element_rec(nums, low, mid)
    right = majority_element_rec(nums, mid + 1, high)

    # If both halves agree, return the common candidate
    if left == right:
        return left

    # Count both candidates in the current interval
    left_count = sum(1 for i in range(low, high + 1) if nums[i] == left)
    right_count = sum(1 for i in range(low, high + 1) if nums[i] == right)

    return left if left_count > right_count else right


# Example usage
print(majority_element([3, 3, 4, 2, 4, 4, 2, 4, 4]))  # 4
print(majority_element([1, 2, 3, 4]))                 # None


###############################################################################
# Exercise 10.8
# Checking whether a binary tree is a valid BST
# Source label: lst:solution_valid_bst
###############################################################################
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root, lower=float('-inf'), upper=float('inf')):
    # An empty tree is a valid BST
    if root is None:
        return True

    # The current node must lie strictly between the allowed bounds
    if not (lower < root.val < upper):
        return False

    # Recursively check the left and right subtrees with updated bounds
    return (is_valid_bst(root.left, lower, root.val) and
            is_valid_bst(root.right, root.val, upper))


# Test cases
empty_tree = None
single_node = TreeNode(1)
valid_bst = TreeNode(2, TreeNode(1), TreeNode(3))
invalid_bst_right = TreeNode(5, TreeNode(1), TreeNode(4, TreeNode(3), TreeNode(6)))
invalid_bst_left = TreeNode(10, TreeNode(5, TreeNode(1), TreeNode(12)), TreeNode(15))

tests = [
    (empty_tree, True),
    (single_node, True),
    (valid_bst, True),
    (invalid_bst_right, False),
    (invalid_bst_left, False)
]

for index, (tree, expected) in enumerate(tests, 1):
    result = is_valid_bst(tree)
    print(f"Test case {index}: {'Passed' if result == expected else 'Failed'}")


###############################################################################
# Exercise 10.9
# Shortest path in an unweighted graph using BFS
# Source label: lst:solution_shortest_path_bfs
###############################################################################
from collections import deque

def shortest_path_bfs(graph, start, end):
    # If the start and end vertices are the same, the path contains one vertex
    if start == end:
        return [start]

    # Mark the start vertex as visited and store the current path
    visited = {start}
    queue = deque([(start, [start])])

    while queue:
        vertex, path = queue.popleft()

        # Explore the neighbors of the current vertex
        for neighbor in graph.get(vertex, []):
            if neighbor == end:
                return path + [neighbor]

            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    # No path exists between start and end
    return None


# Test cases
graphs = {
    "simple_path": ({'A': ['B'], 'B': ['C'], 'C': ['D'], 'D': []}, 'A', 'D'),
    "with_branches": ({'A': ['B', 'C'], 'B': ['D'], 'C': ['D'], 'D': ['E'], 'E': []}, 'A', 'E'),
    "disconnected": ({'A': ['B'], 'B': [], 'C': ['D'], 'D': []}, 'A', 'D'),
    "cycle": ({'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['A', 'D'], 'D': ['E'], 'E': ['B']}, 'A', 'E'),
    "single_node": ({'A': ['B', 'C'], 'B': ['C'], 'C': ['D'], 'D': []}, 'A', 'A')
}

for name, (graph, start, end) in graphs.items():
    result = shortest_path_bfs(graph, start, end)
    print(f"Test {name.replace('_', ' ').title()}: {result}")


###############################################################################
# Exercise 10.10
# Cycle detection in a directed graph
# Source label: lst:solution_directed_cycle_detection
###############################################################################
def has_cycle(graph):
    visited = set()
    recursion_stack = set()

    for vertex in graph:
        if vertex not in visited:
            if dfs_cycle(graph, vertex, visited, recursion_stack):
                return True

    return False


def dfs_cycle(graph, vertex, visited, recursion_stack):
    visited.add(vertex)
    recursion_stack.add(vertex)

    for neighbor in graph[vertex]:
        if neighbor not in visited:
            if dfs_cycle(graph, neighbor, visited, recursion_stack):
                return True
        elif neighbor in recursion_stack:
            return True

    recursion_stack.remove(vertex)
    return False


# Test cases
graphs = {
    "no_cycle": {'A': ['B'], 'B': ['C'], 'C': []},
    "simple_cycle": {'A': ['B'], 'B': ['A']},
    "complex_cycle": {'A': ['B'], 'B': ['C', 'D'], 'C': ['E'], 'D': [], 'E': ['B']},
    "disjoint_graph_with_cycle": {'A': ['B'], 'B': ['C'], 'C': ['A'], 'D': ['E'], 'E': []},
    "graph_with_self_loop": {'A': ['A'], 'B': []},
    "empty_graph": {}
}

for name, graph in graphs.items():
    result = has_cycle(graph)
    print(f"Test {name.replace('_', ' ').title()}: {result}")


###############################################################################
# Exercise 10.11
# Lowest common ancestor in a binary search tree
# Source label: lst:solution_lowest_common_ancestor
###############################################################################
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def lowest_common_ancestor(root, p, q):
    # If the tree is empty, no ancestor can be found
    if root is None:
        return None

    # If both values are smaller, search in the left subtree
    if p.val < root.val and q.val < root.val:
        return lowest_common_ancestor(root.left, p, q)

    # If both values are greater, search in the right subtree
    if p.val > root.val and q.val > root.val:
        return lowest_common_ancestor(root.right, p, q)

    # Otherwise, the current node is the lowest common ancestor
    return root


# Example usage
root = TreeNode(6)
root.left = TreeNode(2)
root.right = TreeNode(8)
root.left.left = TreeNode(0)
root.left.right = TreeNode(4)
root.left.right.left = TreeNode(3)
root.left.right.right = TreeNode(5)
root.right.left = TreeNode(7)
root.right.right = TreeNode(9)

p = root.left              # Node with value 2
q = root.right            # Node with value 8
ancestor = lowest_common_ancestor(root, p, q)
print(ancestor.val)       # 6


###############################################################################
# Exercise 10.12
# Basic hash table with insertion, deletion, and retrieval
# Source label: lst:solution_basic_hash_table
###############################################################################
class HashTable:
    def __init__(self, size=10):
        # Create a table containing empty buckets
        self.size = size
        self.table = [[] for _ in range(size)]

    def _hash(self, key):
        # Compute an index for a string key
        return sum(ord(char) for char in key) % self.size

    def insert(self, key, value):
        index = self._hash(key)
        bucket = self.table[index]

        # Update the value if the key already exists
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return

        # Otherwise, append a new key-value pair
        bucket.append((key, value))

    def retrieve(self, key):
        index = self._hash(key)
        bucket = self.table[index]

        # Search for the key in the corresponding bucket
        for existing_key, value in bucket:
            if existing_key == key:
                return value

        # Return None if the key is not found
        return None

    def delete(self, key):
        index = self._hash(key)
        bucket = self.table[index]

        # Remove the key-value pair if the key is found
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[i]
                return True

        # Return False if the key does not exist
        return False


# Example usage
ht = HashTable(size=5)

ht.insert("name", "Alice")
ht.insert("age", 30)
ht.insert("city", "Paris")

print(ht.retrieve("name"))  # Alice
print(ht.retrieve("age"))   # 30

ht.insert("name", "Bob")    # Update the existing key
print(ht.retrieve("name"))  # Bob

ht.delete("age")
print(ht.retrieve("age"))   # None


###############################################################################
# Exercise 10.13
# Checking whether two strings are anagrams using a hash table
# Source label: lst:solution_anagrams_hash_table
###############################################################################
def are_anagrams(str1, str2):
    # Strings of different lengths cannot be anagrams
    if len(str1) != len(str2):
        return False

    # Count the occurrences of each character in the first string
    counts = {}
    for char in str1:
        counts[char] = counts.get(char, 0) + 1

    # Decrease the counts using the characters of the second string
    for char in str2:
        if char not in counts:
            return False

        counts[char] -= 1

        # Remove the entry when its count becomes zero
        if counts[char] == 0:
            del counts[char]

    # If the dictionary is empty, the strings are anagrams
    return len(counts) == 0


# Example usage
print(are_anagrams("listen", "silent"))  # True
print(are_anagrams("hello", "world"))    # False


###############################################################################
# Exercise 10.14
# Hash table with automatic resizing
# Source label: lst:solution_resizable_hash_table
###############################################################################
class HashTable:
    def __init__(self, size=8, load_factor_threshold=0.7):
        # Create the initial table and store the resizing threshold
        self.size = size
        self.load_factor_threshold = load_factor_threshold
        self.count = 0
        self.table = [[] for _ in range(size)]

    def _hash(self, key):
        # Compute an index for a string key
        return sum(ord(char) for char in key) % self.size

    def _insert_without_resize(self, key, value):
        index = self._hash(key)
        bucket = self.table[index]

        # Update the value if the key already exists
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return False

        # Otherwise, insert a new key-value pair
        bucket.append((key, value))
        self.count += 1
        return True

    def insert(self, key, value):
        # Insert the new key-value pair
        inserted = self._insert_without_resize(key, value)

        # Resize the table if the load factor becomes too large
        if inserted and self.count / self.size > self.load_factor_threshold:
            self._resize()

    def retrieve(self, key):
        index = self._hash(key)
        bucket = self.table[index]

        # Search for the key in the corresponding bucket
        for existing_key, value in bucket:
            if existing_key == key:
                return value

        # Return None if the key is not found
        return None

    def _resize(self):
        # Save the old table
        old_table = self.table

        # Create a new table with twice as many slots
        self.size *= 2
        self.table = [[] for _ in range(self.size)]
        self.count = 0

        # Reinsert all existing entries into the new table
        for bucket in old_table:
            for key, value in bucket:
                self._insert_without_resize(key, value)


# Example usage
ht = HashTable(size=4, load_factor_threshold=0.75)

print("Initial size:", ht.size)

ht.insert("apple", 5)
ht.insert("banana", 3)
ht.insert("orange", 7)
ht.insert("grape", 2)   # This insertion triggers resizing

print("New size:", ht.size)
print(ht.retrieve("apple"))   # 5
print(ht.retrieve("banana"))  # 3
print(ht.retrieve("orange"))  # 7
print(ht.retrieve("grape"))   # 2


###############################################################################
# Exercise 10.15
# Finding the first non-repeated character using a hash table
# Source label: lst:solution_first_non_repeated
###############################################################################
def first_non_repeated_character(s):
    # Count the occurrences of each character
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1

    # Return the first character that appears only once
    for char in s:
        if counts[char] == 1:
            return char

    # Return None if every character is repeated
    return None


# Example usage
print(first_non_repeated_character("teeter"))   # r
print(first_non_repeated_character("aabbcc"))   # None
print(first_non_repeated_character("swiss"))    # w

