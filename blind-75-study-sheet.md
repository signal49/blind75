# LeetCode Blind 75 — Python 3 Coding Study Sheet

> **75 Problems · 18 Pattern Categories · Reusable Python 3 Templates · Algorithm Hints**

---

## How to Use This Study Sheet

1. **Go by pattern, not by problem number.** Work through one category at a time so your brain internalizes the underlying template before switching contexts.
2. **Time-box every attempt (20–30 minutes).** If you are stuck after ~25 minutes, read the **Algorithm Hint** below, study the corresponding **Python 3 Template**, and implement it.
3. **Use spaced repetition.** Mark the checkbox `[x]` only after you can re-solve the problem from scratch a few days later without peeking.
4. **Narrate complexity out loud.** Before coding, state your approach and target **Time / Space** Big-O.

---

## Part 1: Pattern Recognition Quick-Reference

| Problem Signal / Keywords | Go-To Pattern |
| :--- | :--- |
| Unsorted array, pair sum, duplicates, grouping, O(1) lookup | **Hash Map / Hash Set** |
| Sorted array, palindrome, pair/triplet sum, container/water | **Two Pointers (Opposite Direction)** |
| Contiguous subarray/substring, longest/shortest with constraint | **Sliding Window** |
| Matching brackets, nested structure, next greater/smaller | **Stack / Monotonic Stack** |
| Sorted or rotated sorted array, O(log n) search | **Binary Search** |
| Linked list cycle, middle node, in-place reversal, merge K lists | **Fast/Slow Pointers / Dummy Node / Heap** |
| Tree depth, path sum, LCA, BST validation, level-by-level | **Tree DFS (Recursion) / Tree BFS (Queue)** |
| Prefix matching, dictionary words, wildcard search on grid | **Trie (Prefix Tree) + Backtracking** |
| Running median, top-K elements, merge K sorted streams | **Heap / Two Heaps** |
| All combinations/subsets, word search on 2D grid | **Backtracking** |
| Connected components, islands, shortest path, prerequisites | **Graph DFS/BFS, Topological Sort, Union-Find** |
| Counting ways, min/max cost, overlapping subproblems, subsequence | **1-D / 2-D Dynamic Programming** |
| Overlapping time ranges, scheduling, minimum removals | **Intervals (Sort by Start/End + Sweep)** |
| Local optimal choice gives global optimum (reachability, max subarray) | **Greedy / Kadane's** |
| Single non-duplicate, bit counts, addition without `+`, missing number | **Bit Manipulation** |

---

## Part 2: Reusable Python 3 Templates

### 1. Hash Map & Prefix/Suffix Product
```python
from collections import defaultdict, Counter

# Frequency / Complement Lookup
def two_sum_template(nums: list[int], target: int) -> list[int]:
    seen = {}  # val -> index
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []

# Prefix & Suffix Pass (O(1) extra space excluding output)
def prefix_suffix_template(nums: list[int]) -> list[int]:
    n = len(nums)
    res = [1] * n
    prefix = 1
    for i in range(n):
        res[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        res[i] *= suffix
        suffix *= nums[i]
    return res
```

### 2. Two Pointers (Opposite Direction)
```python
def two_pointers_opposite(arr: list[int], target: int) -> list[int]:
    left, right = 0, len(arr) - 1
    while left < right:
        curr = arr[left] + arr[right]
        if curr == target:
            return [left, right]
        elif curr < target:
            left += 1
        else:
            right -= 1
    return []
```

### 3. Sliding Window (Flexible Longest & Shortest)
```python
from collections import defaultdict

# Longest valid window
def sliding_window_longest(s: str) -> int:
    counts = defaultdict(int)
    left = ans = 0
    for right, ch in enumerate(s):
        counts[ch] += 1
        while window_invalid(counts):  # shrink until valid
            counts[s[left]] -= 1
            left += 1
        ans = max(ans, right - left + 1)
    return ans

# Shortest valid window (e.g., Minimum Window Substring)
def sliding_window_shortest(s: str, t: str) -> str:
    need = Counter(t)
    missing = len(t)
    left = best_start = 0
    best_len = float("inf")

    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1

        while missing == 0:  # valid: shrink to minimize
            if right - left + 1 < best_len:
                best_len = right - left + 1
                best_start = left
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1

    return "" if best_len == float("inf") else s[best_start : best_start + best_len]
```

### 4. Stack (Bracket Matching)
```python
def is_valid_brackets(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return not stack
```

### 5. Binary Search (Rotated & Boundary)
```python
def binary_search_template(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        # Check which half is sorted in rotated array
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1
```

### 6. Linked List (Dummy Node, Fast/Slow, Reversal)
```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_list(head: ListNode | None) -> ListNode | None:
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev

def find_middle(head: ListNode | None) -> ListNode | None:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

### 7. Binary Tree (DFS Recursion & BFS Level Order)
```python
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def tree_dfs(root: TreeNode | None) -> int:
    if not root:
        return 0
    left = tree_dfs(root.left)
    right = tree_dfs(root.right)
    return 1 + max(left, right)

def tree_bfs(root: TreeNode | None) -> list[list[int]]:
    if not root:
        return []
    res, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(level)
    return res
```

### 8. Trie (Prefix Tree)
```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_end = True

    def search(self, word: str) -> bool:
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]
        return curr.is_end
```

### 9. Heap / Two Heaps (Running Median & Top-K)
```python
import heapq

# Two Heaps: max-heap (negated) for lower half, min-heap for upper half
class MedianFinder:
    def __init__(self):
        self.small = []  # max-heap via negative values
        self.large = []  # min-heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        # Ensure max(small) <= min(large)
        if self.small and self.large and (-self.small[0] > self.large[0]):
            heapq.heappush(self.large, -heapq.heappop(self.small))
        # Balance sizes (difference at most 1)
        if len(self.small) > len(self.large) + 1:
            heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small) + 1:
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        if len(self.large) > len(self.small):
            return float(self.large[0])
        return (-self.small[0] + self.large[0]) / 2.0
```

### 10. Backtracking (Combinations & Grid Search)
```python
def backtrack_combinations(candidates: list[int], target: int) -> list[list[int]]:
    res = []

    def dfs(start: int, path: list[int], total: int) -> None:
        if total == target:
            res.append(path[:])
            return
        if total > target:
            return
        for i in range(start, len(candidates)):
            path.append(candidates[i])
            dfs(i, path, total + candidates[i])  # pass i+1 if reuse disallowed
            path.pop()

    dfs(0, [], 0)
    return res
```

### 11. Graph Traversal (Matrix Grid DFS/BFS)
```python
from collections import deque

def grid_traversal(grid: list[list[str]]) -> int:
    rows, cols = len(grid), len(grid[0])
    visited = set()
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def bfs(r: int, c: int) -> None:
        q = deque([(r, c)])
        visited.add((r, c))
        while q:
            cr, cc = q.popleft()
            for dr, dc in dirs:
                nr, nc = cr + dr, cc + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] == "1":
                    visited.add((nr, nc))
                    q.append((nr, nc))

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                bfs(r, c)
                count += 1
    return count
```

### 12. Topological Sort (Kahn's Algorithm) & Union-Find (DSU)
```python
from collections import deque, defaultdict

def topo_sort_kahns(num_nodes: int, edges: list[list[int]]) -> list[int]:
    adj = defaultdict(list)
    indegree = [0] * num_nodes
    for dst, src in edges:
        adj[src].append(dst)
        indegree[dst] += 1

    q = deque([i for i in range(num_nodes) if indegree[i] == 0])
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        for nxt in adj[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)
    return order if len(order) == num_nodes else []

class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [1] * n
        self.components = n

    def find(self, x: int) -> int:
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]  # path compression
            x = self.parent[x]
        return x

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False  # already connected (cycle!)
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        self.rank[rx] += self.rank[ry]
        self.components -= 1
        return True
```

### 13. Dynamic Programming (1-D & 2-D)
```python
# 1-D DP (Space-Optimized Rolling Variables)
def dp_1d_template(nums: list[int]) -> int:
    prev2 = prev1 = 0
    for x in nums:
        curr = max(prev1, prev2 + x)
        prev2, prev1 = prev1, curr
    return prev1

# 2-D DP (Dual Sequence / Grid)
def dp_2d_lcs(text1: str, text2: str) -> int:
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if text1[i] == text2[j]:
                dp[i][j] = 1 + dp[i + 1][j + 1]
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])
    return dp[0][0]
```

### 14. Intervals (Sort by Start, Sweep & Merge)
```python
def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
```

### 15. Bit Manipulation Essentials
```python
# Count set bits (Brian Kernighan's trick: clears lowest set bit)
def count_bits(n: int) -> int:
    res = 0
    while n:
        n &= n - 1
        res += 1
    return res

# XOR all elements to find single/missing number
def missing_number_xor(nums: list[int]) -> int:
    res = len(nums)
    for i, x in enumerate(nums):
        res ^= i ^ x
    return res
```

---

## Part 3: Complete Blind 75 Problem List & Algorithm Hints

### 1. Arrays & Hashing (8 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 1 | 1 | **Two Sum** | Easy | Store `{value: index}` in a hash map; for each `x`, check if `target - x` is already seen. | O(n) / O(n) |
| [ ] | 2 | 217 | **Contains Duplicate** | Easy | Insert elements into a `set`; return `True` if an element already exists (or compare `len(set(nums)) < len(nums)`). | O(n) / O(n) |
| [ ] | 3 | 242 | **Valid Anagram** | Easy | Compare character frequency maps (`Counter(s) == Counter(t)`) or a fixed 26-int array. | O(n) / O(1) |
| [ ] | 4 | 49 | **Group Anagrams** | Medium | Use a 26-element character count `tuple` as the dictionary key to group strings in O(n · k) without sorting each string. | O(n·k) / O(n·k) |
| [ ] | 5 | 347 | **Top K Frequent Elements** | Medium | Count frequencies with `Counter`, then use **Bucket Sort** (`buckets[freq]`) of size `n + 1` and scan from high to low. | O(n) / O(n) |
| [ ] | 6 | 238 | **Product of Array Except Self** | Medium | Do two passes: store running **prefix** product left-to-right, then multiply by running **suffix** product right-to-left. | O(n) / O(1) |
| [ ] | 7 | 271 | **Encode and Decode Strings** *(Premium)* | Medium | Prefix each string with `f"{len(s)}#"` so the decoder reads the exact length before slicing, handling any delimiter inside strings. | O(n) / O(1) |
| [ ] | 8 | 128 | **Longest Consecutive Sequence** | Medium | Put all numbers in a `set`; only start counting upward from `x` when `x - 1` is **not** in the set (sequence start). | O(n) / O(n) |

### 2. Two Pointers (3 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 9 | 125 | **Valid Palindrome** | Easy | Use `left` and `right` pointers from ends; skip non-alphanumeric chars (`isalnum()`) and compare `.lower()`. | O(n) / O(1) |
| [ ] | 10 | 15 | **3Sum** | Medium | Sort `nums`; fix `i` (skipping duplicates), then run opposite-direction Two Pointers (`l, r`) to find `-nums[i]`. | O(n²) / O(1) |
| [ ] | 11 | 11 | **Container With Most Water** | Medium | Start `l=0, r=n-1`; compute area `min(h[l], h[r]) * (r - l)` and greedily move the **shorter** pointer inward. | O(n) / O(1) |

### 3. Sliding Window (4 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 12 | 121 | **Best Time to Buy and Sell Stock** | Easy | Track `min_price` seen so far as you scan left-to-right; update `max_profit = max(max_profit, price - min_price)`. | O(n) / O(1) |
| [ ] | 13 | 3 | **Longest Substring Without Repeating Characters** | Medium | Expand `right`; if `s[right]` is in `char_set`, shrink `left` while removing `s[left]` until unique, then update max length. | O(n) / O(min(n,m)) |
| [ ] | 14 | 424 | **Longest Repeating Character Replacement** | Medium | Window is valid while `(right - left + 1) - max_freq <= k`. Track `max_freq` in window; shrink `left` when invalid. | O(n) / O(1) |
| [ ] | 15 | 76 | **Minimum Window Substring** | Hard | Use `need` counter + `missing` count; expand `right` until `missing == 0`, then shrink `left` to record minimum valid window. | O(n + m) / O(m) |

### 4. Stack (1 Problem)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 16 | 20 | **Valid Parentheses** | Easy | Push opening brackets to a stack; on a closing bracket, verify the stack is non-empty and its top matches the pair. | O(n) / O(n) |

### 5. Binary Search (2 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 17 | 153 | **Find Minimum in Rotated Sorted Array** | Medium | Compare `nums[mid]` with `nums[right]`: if `nums[mid] > nums[right]`, min is in right half (`l = mid + 1`), else `r = mid`. | O(log n) / O(1) |
| [ ] | 18 | 33 | **Search in Rotated Sorted Array** | Medium | At `mid`, at least one half (`[l..mid]` or `[mid..r]`) is sorted; check if `target` lies in the sorted half to discard the other. | O(log n) / O(1) |

### 6. Linked List (6 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 19 | 206 | **Reverse Linked List** | Easy | Iterate with `prev = None, curr = head`; save `curr.next`, point `curr.next = prev`, advance `prev, curr`. | O(n) / O(1) |
| [ ] | 20 | 21 | **Merge Two Sorted Lists** | Easy | Use a `dummy` node and `tail` pointer; attach the smaller of `l1.val` and `l2.val`, then append any remaining tail. | O(n + m) / O(1) |
| [ ] | 21 | 143 | **Reorder List** | Medium | 1) Find middle with slow/fast; 2) Reverse second half; 3) Alternate-merge first half and reversed second half. | O(n) / O(1) |
| [ ] | 22 | 19 | **Remove Nth Node From End of List** | Medium | Use a `dummy` node; advance `fast` by `n` steps, then move `slow` and `fast` together until `fast.next` is `None`. | O(n) / O(1) |
| [ ] | 23 | 141 | **Linked List Cycle** | Easy | Floyd's Tortoise & Hare: `slow` moves 1 step, `fast` moves 2 steps; if `slow == fast`, a cycle exists. | O(n) / O(1) |
| [ ] | 24 | 23 | **Merge K Sorted Lists** | Hard | Use a min-heap of `(node.val, idx, node)` (or divide-and-conquer pairwise merge) to always pop the smallest head. | O(N log k) / O(k) |

### 7. Trees (11 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 25 | 226 | **Invert Binary Tree** | Easy | Recursively swap `root.left, root.right = invert(root.right), invert(root.left)`. | O(n) / O(h) |
| [ ] | 26 | 104 | **Maximum Depth of Binary Tree** | Easy | Base case `None -> 0`; return `1 + max(maxDepth(root.left), maxDepth(root.right))`. | O(n) / O(h) |
| [ ] | 27 | 100 | **Same Tree** | Easy | If both `None` return `True`; if one `None` or `p.val != q.val` return `False`; recurse on left and right. | O(n) / O(h) |
| [ ] | 28 | 572 | **Subtree of Another Tree** | Easy | At each node in `root`, check `isSameTree(root, subRoot)` or recurse into `root.left` / `root.right`. | O(n·m) / O(h) |
| [ ] | 29 | 235 | **Lowest Common Ancestor of a BST** | Medium | Use BST property: if both `p, q < root`, go left; if both `> root`, go right; otherwise `root` is the split point (LCA). | O(h) / O(1) |
| [ ] | 30 | 102 | **Binary Tree Level Order Traversal** | Medium | Standard BFS with `deque`; loop `for _ in range(len(q))` to group all nodes at the current depth. | O(n) / O(n) |
| [ ] | 31 | 98 | **Validate Binary Search Tree** | Medium | Pass `(low, high)` bounds down DFS: `low < node.val < high`, updating bounds to `(low, node.val)` and `(node.val, high)`. | O(n) / O(h) |
| [ ] | 32 | 230 | **Kth Smallest Element in a BST** | Medium | Inorder traversal (`Left -> Node -> Right`) visits BST nodes in sorted order; stop at the `k`-th popped node. | O(h + k) / O(h) |
| [ ] | 33 | 105 | **Construct Binary Tree from Preorder and Inorder** | Medium | `preorder[0]` is root; locate its index `mid` in `inorder` (using a value->index map) to split left/right subtree sizes. | O(n) / O(n) |
| [ ] | 34 | 124 | **Binary Tree Maximum Path Sum** | Hard | DFS returns max single-branch gain `node.val + max(0, left, right)`, while updating global max with `node.val + left + right`. | O(n) / O(h) |
| [ ] | 35 | 297 | **Serialize and Deserialize Binary Tree** | Hard | Preorder DFS emitting `"N"` for `None` nodes separated by commas; deserialize using an iterator consuming tokens in preorder. | O(n) / O(n) |

### 8. Tries (3 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 36 | 208 | **Implement Trie (Prefix Tree)** | Medium | Each `TrieNode` holds `children = {}` and `is_end = False`; `insert`, `search`, and `startsWith` walk characters. | O(L) / O(N·L) |
| [ ] | 37 | 211 | **Design Add and Search Words Data Structure** | Medium | Trie + DFS for `search`: when encountering `'.'`, recursively branch over all `curr.children.values()`. | O(L) / O(N·L) |
| [ ] | 38 | 212 | **Word Search II** | Hard | Build a Trie of all target words, then run backtracking DFS from each grid cell; prune matched words from Trie to avoid TLE. | O(M·N·4^L) / O(W·L) |

### 9. Heap / Priority Queue (1 Problem)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 39 | 295 | **Find Median from Data Stream** | Hard | Maintain a max-heap (`small`, negated) and min-heap (`large`) kept balanced within size 1; median is top(s). | O(log n) add, O(1) find |

### 10. Backtracking (2 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 40 | 39 | **Combination Sum** | Medium | DFS with `(start_idx, path, remaining)`; branch to include `candidates[i]` (staying at `i`) or advance to `i + 1`. | O(2^T) / O(T) |
| [ ] | 41 | 79 | **Word Search** | Medium | DFS from each cell matching `word[0]`; temporarily mark `board[r][c] = "#"` as visited, then restore on backtrack. | O(M·N·4^L) / O(L) |

### 11. Graphs (6 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 42 | 200 | **Number of Islands** | Medium | Iterate grid; whenever `"1"` is found, increment count and flood-fill (`"0"` or `visited`) via DFS/BFS. | O(M·N) / O(M·N) |
| [ ] | 43 | 133 | **Clone Graph** | Medium | Hash map `{old_node: new_node}` + DFS/BFS; create clone on first visit and recursively clone all neighbors. | O(V + E) / O(V) |
| [ ] | 44 | 417 | **Pacific Atlantic Water Flow** | Medium | Reverse flow: start multi-source DFS/BFS from Pacific edges and Atlantic edges moving **uphill** (`next_h >= curr_h`); intersect sets. | O(M·N) / O(M·N) |
| [ ] | 45 | 207 | **Course Schedule** | Medium | Directed cycle detection: use Kahn's Topological Sort (BFS `indegree == 0`) or 3-state DFS (`unvisited/visiting/visited`). | O(V + E) / O(V + E) |
| [ ] | 46 | 323 | **Number of Connected Components in an Undirected Graph** *(Premium)* | Medium | Initialize `components = n` in Union-Find; decrement `components` each time `union(u, v)` merges two distinct roots. | O(V + E·α(V)) / O(V) |
| [ ] | 47 | 261 | **Graph Valid Tree** *(Premium)* | Medium | A graph is a valid tree iff `len(edges) == n - 1` **and** it has 1 connected component (no cycles via Union-Find or DFS). | O(V + E·α(V)) / O(V) |

### 12. Advanced Graphs (1 Problem)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 48 | 269 | **Alien Dictionary** *(Premium)* | Hard | Compare adjacent words to find first differing char -> directed edge `c1 -> c2`; check prefix-invalid case, then run Kahn's Topo Sort. | O(C) / O(1) |

### 13. 1-D Dynamic Programming (10 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 49 | 70 | **Climbing Stairs** | Easy | Fibonacci recurrence `dp[i] = dp[i-1] + dp[i-2]` using two rolling variables. | O(n) / O(1) |
| [ ] | 50 | 198 | **House Robber** | Medium | `rob = max(prev1, prev2 + num)` at each house; track only the last two states. | O(n) / O(1) |
| [ ] | 51 | 213 | **House Robber II** | Medium | Houses form a circle, so first and last cannot both be robbed: return `max(rob_linear(nums[:-1]), rob_linear(nums[1:]))`. | O(n) / O(1) |
| [ ] | 52 | 5 | **Longest Palindromic Substring** | Medium | Expand around center from every index `i` (odd length `i, i` and even length `i, i+1`) and track longest slice. | O(n²) / O(1) |
| [ ] | 53 | 647 | **Palindromic Substrings** | Medium | Same expand-around-center technique: increment `count` for every valid palindrome expansion `(l, r)`. | O(n²) / O(1) |
| [ ] | 54 | 91 | **Decode Ways** | Medium | `dp[i]` = ways from `i`: if `s[i] != '0'`, add `dp[i+1]`; if `10 <= int(s[i:i+2]) <= 26`, add `dp[i+2]`. | O(n) / O(1) |
| [ ] | 55 | 322 | **Coin Change** | Medium | Unbounded knapsack: `dp[a] = min(dp[a], 1 + dp[a - coin])` for `a` in `1..amount`, initialized to `amount + 1`. | O(A·C) / O(A) |
| [ ] | 56 | 152 | **Maximum Product Subarray** | Medium | Track both `curr_max` and `curr_min` (since a negative flips min to max): update using `(x, x*curr_max, x*curr_min)`. | O(n) / O(1) |
| [ ] | 57 | 139 | **Word Break** | Medium | `dp[i]` is `True` if `s[i:]` can be segmented: check `dp[i + len(w)]` for each word `w` matching `s[i:i+len(w)]`. | O(n·m·k) / O(n) |
| [ ] | 58 | 300 | **Longest Increasing Subsequence** | Medium | O(n²) DP (`dp[i] = max(1 + dp[j])` for `j < i, nums[j] < nums[i]`) or O(n log n) patience sorting with `bisect_left`. | O(n log n) / O(n) |

### 14. 2-D Dynamic Programming (2 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 59 | 62 | **Unique Paths** | Medium | `dp[r][c] = dp[r+1][c] + dp[r][c+1]` (or single 1-D row updated right-to-left). | O(m·n) / O(n) |
| [ ] | 60 | 1143 | **Longest Common Subsequence** | Medium | If `t1[i] == t2[j]`: `1 + dp[i+1][j+1]`; else `max(dp[i+1][j], dp[i][j+1])`. | O(m·n) / O(m·n) |

### 15. Greedy (2 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 61 | 53 | **Maximum Subarray** | Medium | Kadane's Algorithm: reset `curr_sum = 0` whenever `curr_sum < 0` before adding `num`; track global `max_sum`. | O(n) / O(1) |
| [ ] | 62 | 55 | **Jump Game** | Medium | Scan backwards (shifting `goal = i` if `i + nums[i] >= goal`) or forwards (tracking `max_reach = max(max_reach, i + nums[i])`). | O(n) / O(1) |

### 16. Intervals (5 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 63 | 57 | **Insert Interval** | Medium | Append intervals ending before `new[0]`, merge overlapping intervals into `new`, then append remaining intervals. | O(n) / O(n) |
| [ ] | 64 | 56 | **Merge Intervals** | Medium | Sort by `start`; if `curr[0] <= merged[-1][1]`, extend `merged[-1][1] = max(...)`, else append `curr`. | O(n log n) / O(n) |
| [ ] | 65 | 435 | **Non-overlapping Intervals** | Medium | Sort by `start` (or `end`); on overlap, greedily keep the interval with the **smaller end** to minimize future conflicts. | O(n log n) / O(1) |
| [ ] | 66 | 252 | **Meeting Rooms** *(Premium)* | Easy | Sort by `start`; return `False` if any `intervals[i][0] < intervals[i-1][1]`. | O(n log n) / O(1) |
| [ ] | 67 | 253 | **Meeting Rooms II** *(Premium)* | Medium | Sort `starts` and `ends` separately; two-pointer sweep incrementing `rooms` on `start < end` and decrementing on `end <= start`. | O(n log n) / O(n) |

### 17. Math & Geometry (3 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 68 | 48 | **Rotate Image** | Medium | Rotate 90° clockwise in-place by doing: **1) Transpose** (`matrix[i][j] <-> matrix[j][i]`), then **2) Reverse each row**. | O(n²) / O(1) |
| [ ] | 69 | 54 | **Spiral Matrix** | Medium | Maintain 4 boundaries (`top, bottom, left, right`); peel top row, right col, bottom row, left col while shrinking bounds. | O(m·n) / O(1) |
| [ ] | 70 | 73 | **Set Matrix Zeroes** | Medium | Use first row and first column as O(1) in-place markers (plus one extra flag `row0_zero` for row 0 overlap). | O(m·n) / O(1) |

### 18. Bit Manipulation (5 Problems)
| Done | # | LC # | Problem | Difficulty | Algorithm Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 71 | 191 | **Number of 1 Bits** | Easy | Repeatedly clear lowest set bit with `n &= (n - 1)` and increment counter until `n == 0`. | O(1) / O(1) |
| [ ] | 72 | 338 | **Counting Bits** | Easy | DP with offset of powers of 2: `dp[i] = 1 + dp[i - offset]` (or `dp[i] = dp[i >> 1] + (i & 1)`). | O(n) / O(n) |
| [ ] | 73 | 190 | **Reverse Bits** | Easy | Loop `i` from `0..31`: extract bit `(n >> i) & 1` and OR it into position `31 - i` of `res`. | O(1) / O(1) |
| [ ] | 74 | 268 | **Missing Number** | Easy | XOR all indices `0..n` with all values in `nums` (or use Gauss sum `n*(n+1)//2 - sum(nums)`). | O(n) / O(1) |
| [ ] | 75 | 371 | **Sum of Two Integers** | Medium | Sum without carry via `a ^ b`, carry via `(a & b) << 1`; in Python, mask with `0xFFFFFFFF` to handle 32-bit signed ints. | O(1) / O(1) |
