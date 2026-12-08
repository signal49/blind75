# LeetCode Blind 75 — Rust Coding Study Sheet

> **75 Problems · 18 Pattern Categories · Reusable Rust Templates · Algorithm Hints**

---

## How to Use This Study Sheet

1. **Go by pattern, not by problem number.** Work through one category at a time so your brain internalizes the underlying template before switching contexts.
2. **Time-box every attempt (20–30 minutes).** If you are stuck after ~25 minutes, read the **Rust Hint** below, study the corresponding **Rust Template**, and implement it.
3. **Let the compiler teach you.** When the borrow checker rejects your code, read the whole error — it usually names the exact fix. Most Rust-specific hints below are about ownership, not algorithms.
4. **Use spaced repetition.** Mark the checkbox `[x]` only after you can re-solve the problem from scratch a few days later without peeking.
5. **Narrate complexity out loud.** Before coding, state your approach and target **Time / Space** Big-O.
6. **Test locally.** Every solution and template on this sheet lives in `LC-rust/` with unit tests: `cargo test <module>` runs one, `cargo test` runs all.

---

## Part 1: Pattern Recognition Quick-Reference

| Problem Signal / Keywords | Go-To Pattern | Rust Toolkit |
| :--- | :--- | :--- |
| Unsorted array, pair sum, duplicates, grouping, O(1) lookup | **Hash Map / Hash Set** | `HashMap`, `HashSet`, `entry().or_insert()`, `[i32; 26]` |
| Sorted array, palindrome, pair/triplet sum, container/water | **Two Pointers (Opposite Direction)** | `as_bytes()`, `usize` indices, `Ordering` + `match` |
| Contiguous subarray/substring, longest/shortest with constraint | **Sliding Window** | `[usize; 128]` counts, `iter().enumerate()` |
| Matching brackets, nested structure, next greater/smaller | **Stack / Monotonic Stack** | `Vec::push` / `pop() -> Option` |
| Sorted or rotated sorted array, O(log n) search | **Binary Search** | half-open `[lo, hi)`, `partition_point` |
| Linked list cycle, middle node, in-place reversal, merge K lists | **Fast/Slow Pointers / Dummy Node / Heap** | `Option<Box<ListNode>>`, `take()`, `as_deref()` |
| Tree depth, path sum, LCA, BST validation, level-by-level | **Tree DFS (Recursion) / Tree BFS (Queue)** | `Rc<RefCell<TreeNode>>`, `borrow()`, `VecDeque` |
| Prefix matching, dictionary words, wildcard search on grid | **Trie (Prefix Tree) + Backtracking** | `[Option<Box<TrieNode>>; 26]`, `get_or_insert_with` |
| Running median, top-K elements, merge K sorted streams | **Heap / Two Heaps** | `BinaryHeap` (max), `Reverse(x)` (min) |
| All combinations/subsets, word search on 2D grid | **Backtracking** | nested `fn` + `&mut Vec` path |
| Connected components, islands, shortest path, prerequisites | **Graph DFS/BFS, Topological Sort, Union-Find** | `vec![vec![]; n]` adjacency, `VecDeque`, DSU struct |
| Counting ways, min/max cost, overlapping subproblems, subsequence | **1-D / 2-D Dynamic Programming** | rolling `(a, b) = (b, c)`, `vec![vec![0; n+1]; m+1]` |
| Overlapping time ranges, scheduling, minimum removals | **Intervals (Sort by Start/End + Sweep)** | `sort_unstable_by_key`, `last_mut()`, `windows(2)` |
| Local optimal choice gives global optimum (reachability, max subarray) | **Greedy / Kadane's** | `.max()` / `.min()` on integers |
| Single non-duplicate, bit counts, addition without `+`, missing number | **Bit Manipulation** | `u32`, `count_ones()`, `reverse_bits()` |

---

## Part 2: Reusable Rust Templates

### 0. Rust LeetCode Essentials

| You want… | Write this in Rust | Why |
| :--- | :--- | :--- |
| Index a string | `let b = s.as_bytes(); b[i]` | `String` can't be indexed; LeetCode input is ASCII, so bytes are chars |
| Letter → index | `(b - b'a') as usize` | array indices must be `usize` |
| Loop backwards | `for i in (0..n).rev()` | a `usize` counter can never go below 0 |
| Safe "minus one" | half-open ranges `[lo, hi)`, `checked_sub`, `saturating_sub` | `0usize - 1` panics in debug builds |
| Grid neighbours | `r.checked_add_signed(dr)` or `r.wrapping_sub(1)` then `< rows` | avoids negative indices |
| Counter | `*map.entry(k).or_insert(0) += 1` | one lookup, no `KeyError` analogue |
| Min-heap | `BinaryHeap<Reverse<T>>` | `BinaryHeap` is a max-heap |
| Swap / multi-assign | `(a, b) = (b, a + b)` | destructuring assignment |
| Recursion with state | nested `fn dfs(..., res: &mut Vec<_>)` | closures can't easily call themselves |
| Linked-list node | `Option<Box<ListNode>>`; move with `take()`, read with `as_deref()` | one owner per node |
| Tree node | `Option<Rc<RefCell<TreeNode>>>`; `node.borrow().val`, `Rc::clone(&n)` | shared + mutable |
| Two `&mut` rows of a matrix | `let (a, b) = m.split_at_mut(i + 1)` | borrow checker proves they don't overlap |
| `bisect_left` | `v.partition_point(\|&x\| x < target)` | first index where predicate is false |

### 1. Hash Map & Prefix/Suffix Product
```rust
use std::collections::HashMap;

// Frequency / Complement Lookup
pub fn two_sum_template(nums: &[i32], target: i32) -> Option<(usize, usize)> {
    let mut seen: HashMap<i32, usize> = HashMap::new(); // val -> index
    for (i, &x) in nums.iter().enumerate() {
        if let Some(&j) = seen.get(&(target - x)) {
            return Some((j, i));
        }
        seen.insert(x, i);
    }
    None
}

// Counting with the entry API
pub fn frequency_template(nums: &[i32]) -> HashMap<i32, usize> {
    let mut count = HashMap::new();
    for &x in nums {
        *count.entry(x).or_insert(0) += 1;
    }
    count
}

// Prefix & Suffix Pass (O(1) extra space excluding output)
pub fn prefix_suffix_template(nums: &[i32]) -> Vec<i32> {
    let n = nums.len();
    let mut res = vec![1; n];
    let mut prefix = 1;
    for i in 0..n {
        res[i] = prefix;
        prefix *= nums[i];
    }
    let mut suffix = 1;
    for i in (0..n).rev() {
        res[i] *= suffix;
        suffix *= nums[i];
    }
    res
}
```

### 2. Two Pointers (Opposite Direction)
```rust
pub fn two_pointers_opposite(arr: &[i32], target: i32) -> Option<(usize, usize)> {
    if arr.is_empty() {
        return None;
    }
    let (mut left, mut right) = (0, arr.len() - 1); // usize: guard empty input first
    while left < right {
        let curr = arr[left] + arr[right];
        match curr.cmp(&target) {
            std::cmp::Ordering::Equal => return Some((left, right)),
            std::cmp::Ordering::Less => left += 1,
            std::cmp::Ordering::Greater => right -= 1,
        }
    }
    None
}
```

### 3. Sliding Window (Flexible Longest & Shortest)
```rust
// Longest valid window (here: no repeated byte)
pub fn sliding_window_longest(s: &str) -> usize {
    let s = s.as_bytes(); // ASCII input: index bytes, not chars
    let mut counts = [0usize; 128];
    let (mut left, mut ans) = (0, 0);
    for (right, &ch) in s.iter().enumerate() {
        counts[ch as usize] += 1;
        while counts[ch as usize] > 1 {
            // window invalid: shrink until valid
            counts[s[left] as usize] -= 1;
            left += 1;
        }
        ans = ans.max(right - left + 1);
    }
    ans
}

// Shortest valid window (e.g., Minimum Window Substring)
pub fn sliding_window_shortest(s: &str, t: &str) -> String {
    let (s, t) = (s.as_bytes(), t.as_bytes());
    let mut need = [0i32; 128];
    for &ch in t {
        need[ch as usize] += 1;
    }
    let mut missing = t.len();
    let (mut left, mut best_start, mut best_len) = (0, 0, usize::MAX);

    for (right, &ch) in s.iter().enumerate() {
        if need[ch as usize] > 0 {
            missing -= 1;
        }
        need[ch as usize] -= 1;

        while missing == 0 {
            // valid: shrink to minimize
            if right - left + 1 < best_len {
                best_len = right - left + 1;
                best_start = left;
            }
            need[s[left] as usize] += 1;
            if need[s[left] as usize] > 0 {
                missing += 1;
            }
            left += 1;
        }
    }
    if best_len == usize::MAX {
        String::new()
    } else {
        String::from_utf8(s[best_start..best_start + best_len].to_vec()).unwrap()
    }
}
```

### 4. Stack (Bracket Matching)
```rust
pub fn is_valid_brackets(s: &str) -> bool {
    let mut stack = Vec::new();
    for ch in s.chars() {
        match ch {
            '(' | '[' | '{' => stack.push(ch),
            ')' | ']' | '}' => {
                let want = match ch {
                    ')' => '(',
                    ']' => '[',
                    _ => '{',
                };
                if stack.pop() != Some(want) {
                    return false; // pop() on empty gives None, so one check covers both
                }
            }
            _ => {}
        }
    }
    stack.is_empty()
}
```

### 5. Binary Search (Rotated & Boundary)
```rust
pub fn binary_search_template(nums: &[i32], target: i32) -> i32 {
    // Half-open [left, right): right is never "-1", so usize can't underflow
    let (mut left, mut right) = (0, nums.len());
    while left < right {
        let mid = left + (right - left) / 2;
        if nums[mid] == target {
            return mid as i32;
        }
        // Check which half is sorted in rotated array
        if nums[left] <= nums[mid] {
            if nums[left] <= target && target < nums[mid] {
                right = mid;
            } else {
                left = mid + 1;
            }
        } else if nums[mid] < target && target <= nums[right - 1] {
            left = mid + 1;
        } else {
            right = mid;
        }
    }
    -1
}
```

### 6. Linked List (Dummy Node, Fast/Slow, Reversal)
```rust
// Singly-linked list (LeetCode's definition)
#[derive(PartialEq, Eq, Clone, Debug)]
pub struct ListNode {
    pub val: i32,
    pub next: Option<Box<ListNode>>,
}

impl ListNode {
    #[inline]
    pub fn new(val: i32) -> Self {
        ListNode { next: None, val }
    }
}

// Reverse: take() each node off the list and push it onto `prev`
pub fn reverse_list(mut head: Option<Box<ListNode>>) -> Option<Box<ListNode>> {
    let mut prev = None;
    while let Some(mut node) = head {
        head = node.next.take();
        node.next = prev;
        prev = Some(node);
    }
    prev
}

// Fast/Slow on shared references (read-only walk)
pub fn find_middle(head: &Option<Box<ListNode>>) -> Option<&ListNode> {
    let (mut slow, mut fast) = (head.as_deref(), head.as_deref());
    while let Some(next) = fast.and_then(|f| f.next.as_deref()) {
        slow = slow.and_then(|s| s.next.as_deref());
        fast = next.next.as_deref();
    }
    slow
}

// Dummy node + `tail` cursor: build a new list by moving nodes
pub fn merge_two(mut a: Option<Box<ListNode>>, mut b: Option<Box<ListNode>>) -> Option<Box<ListNode>> {
    let mut dummy = ListNode::new(0);
    let mut tail = &mut dummy;
    while let (Some(x), Some(y)) = (a.as_ref(), b.as_ref()) {
        let src = if x.val <= y.val { &mut a } else { &mut b };
        let mut node = src.take().unwrap();
        *src = node.next.take(); // advance the source list
        tail = tail.next.insert(node).as_mut(); // attach and move tail
    }
    tail.next = a.or(b);
    dummy.next
}

// Cut the list after `k` nodes and return the second part
pub fn split_off(head: &mut Option<Box<ListNode>>, k: usize) -> Option<Box<ListNode>> {
    let mut curr = head;
    for _ in 0..k {
        curr = &mut curr.as_mut()?.next; // `?` returns None if the list is too short
    }
    curr.take()
}
```

### 7. Binary Tree (DFS Recursion & BFS Level Order)
```rust
// Binary tree (LeetCode's definition): shared, mutable nodes
#[derive(Debug, PartialEq, Eq)]
pub struct TreeNode {
    pub val: i32,
    pub left: Option<Rc<RefCell<TreeNode>>>,
    pub right: Option<Rc<RefCell<TreeNode>>>,
}

impl TreeNode {
    #[inline]
    pub fn new(val: i32) -> Self {
        TreeNode {
            val,
            left: None,
            right: None,
        }
    }
}

use std::cell::RefCell;
use std::collections::VecDeque;
use std::rc::Rc;

type Tree = Option<Rc<RefCell<TreeNode>>>;

// DFS: borrow() to read a node; recursion takes &Tree to avoid Rc clones
pub fn tree_dfs(root: &Tree) -> i32 {
    match root {
        None => 0,
        Some(node) => {
            let node = node.borrow();
            1 + tree_dfs(&node.left).max(tree_dfs(&node.right))
        }
    }
}

pub fn tree_bfs(root: &Tree) -> Vec<Vec<i32>> {
    let mut res = Vec::new();
    let mut q: VecDeque<Rc<RefCell<TreeNode>>> = root.iter().cloned().collect();
    while !q.is_empty() {
        let mut level = Vec::new();
        for _ in 0..q.len() {
            let node = q.pop_front().unwrap();
            let node = node.borrow();
            level.push(node.val);
            if let Some(l) = &node.left {
                q.push_back(Rc::clone(l));
            }
            if let Some(r) = &node.right {
                q.push_back(Rc::clone(r));
            }
        }
        res.push(level);
    }
    res
}
```

### 8. Trie (Prefix Tree)
```rust
#[derive(Default)]
pub struct TrieNode {
    children: [Option<Box<TrieNode>>; 26], // 'a'..='z'
    is_end: bool,
}

#[derive(Default)]
pub struct Trie {
    root: TrieNode,
}

impl Trie {
    pub fn insert(&mut self, word: &str) {
        let mut curr = &mut self.root;
        for b in word.bytes() {
            curr = curr.children[(b - b'a') as usize].get_or_insert_with(Default::default);
        }
        curr.is_end = true;
    }

    pub fn search(&self, word: &str) -> bool {
        let mut curr = &self.root;
        for b in word.bytes() {
            match &curr.children[(b - b'a') as usize] {
                Some(next) => curr = next,
                None => return false,
            }
        }
        curr.is_end
    }
}
```

### 9. Heap / Two Heaps (Running Median & Top-K)
```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;

// BinaryHeap is a MAX-heap. Wrap values in Reverse(...) for a min-heap.
// Two Heaps: max-heap for lower half, min-heap for upper half
#[derive(Default)]
pub struct MedianFinder {
    small: BinaryHeap<i32>,          // lower half (max on top)
    large: BinaryHeap<Reverse<i32>>, // upper half (min on top)
}

impl MedianFinder {
    pub fn add_num(&mut self, num: i32) {
        self.small.push(num);
        // Ensure max(small) <= min(large)
        let top = self.small.pop().unwrap();
        self.large.push(Reverse(top));
        // Balance sizes: small may hold one extra
        if self.large.len() > self.small.len() {
            let Reverse(x) = self.large.pop().unwrap();
            self.small.push(x);
        }
    }

    pub fn find_median(&self) -> f64 {
        if self.small.len() > self.large.len() {
            *self.small.peek().unwrap() as f64
        } else {
            let Reverse(hi) = *self.large.peek().unwrap();
            (*self.small.peek().unwrap() as f64 + hi as f64) / 2.0
        }
    }
}

// Top-K largest: keep a size-k MIN-heap; anything smaller than its top is out
pub fn top_k_largest(nums: &[i32], k: usize) -> Vec<i32> {
    let mut heap = BinaryHeap::new();
    for &x in nums {
        heap.push(Reverse(x));
        if heap.len() > k {
            heap.pop();
        }
    }
    heap.into_iter().map(|Reverse(x)| x).collect()
}
```

### 10. Backtracking (Combinations & Grid Search)
```rust
pub fn backtrack_combinations(candidates: &[i32], target: i32) -> Vec<Vec<i32>> {
    // Nested fn: pass shared state explicitly (closures can't recurse easily)
    fn dfs(cands: &[i32], start: usize, remain: i32, path: &mut Vec<i32>, res: &mut Vec<Vec<i32>>) {
        if remain == 0 {
            res.push(path.clone());
            return;
        }
        if remain < 0 {
            return;
        }
        for i in start..cands.len() {
            path.push(cands[i]);
            dfs(cands, i, remain - cands[i], path, res); // pass i + 1 if reuse disallowed
            path.pop();
        }
    }

    let mut res = Vec::new();
    dfs(candidates, 0, target, &mut Vec::new(), &mut res);
    res
}
```

### 11. Graph Traversal (Matrix Grid DFS/BFS)
```rust
use std::collections::VecDeque;

pub fn grid_traversal(grid: &[Vec<char>]) -> i32 {
    let (rows, cols) = (grid.len(), grid[0].len());
    let mut visited = vec![vec![false; cols]; rows];
    const DIRS: [(i32, i32); 4] = [(1, 0), (-1, 0), (0, 1), (0, -1)];

    let mut count = 0;
    for r in 0..rows {
        for c in 0..cols {
            if grid[r][c] != '1' || visited[r][c] {
                continue;
            }
            count += 1;
            visited[r][c] = true;
            let mut q = VecDeque::from([(r, c)]);
            while let Some((cr, cc)) = q.pop_front() {
                for (dr, dc) in DIRS {
                    // checked_add_signed -> None if we'd step below 0
                    let (Some(nr), Some(nc)) = (cr.checked_add_signed(dr as isize), cc.checked_add_signed(dc as isize))
                    else {
                        continue;
                    };
                    if nr < rows && nc < cols && !visited[nr][nc] && grid[nr][nc] == '1' {
                        visited[nr][nc] = true;
                        q.push_back((nr, nc));
                    }
                }
            }
        }
    }
    count
}
```

### 12. Topological Sort (Kahn's Algorithm) & Union-Find (DSU)
```rust
use std::collections::VecDeque;

pub fn topo_sort_kahns(num_nodes: usize, edges: &[(usize, usize)]) -> Vec<usize> {
    let mut adj = vec![Vec::new(); num_nodes];
    let mut indegree = vec![0; num_nodes];
    for &(dst, src) in edges {
        adj[src].push(dst);
        indegree[dst] += 1;
    }

    let mut q: VecDeque<usize> = (0..num_nodes).filter(|&i| indegree[i] == 0).collect();
    let mut order = Vec::new();
    while let Some(node) = q.pop_front() {
        order.push(node);
        for &nxt in &adj[node] {
            indegree[nxt] -= 1;
            if indegree[nxt] == 0 {
                q.push_back(nxt);
            }
        }
    }
    if order.len() == num_nodes { order } else { Vec::new() }
}

pub struct UnionFind {
    parent: Vec<usize>,
    size: Vec<usize>,
    pub components: usize,
}

impl UnionFind {
    pub fn new(n: usize) -> Self {
        UnionFind {
            parent: (0..n).collect(),
            size: vec![1; n],
            components: n,
        }
    }

    pub fn find(&mut self, mut x: usize) -> usize {
        while x != self.parent[x] {
            self.parent[x] = self.parent[self.parent[x]]; // path compression
            x = self.parent[x];
        }
        x
    }

    pub fn union(&mut self, x: usize, y: usize) -> bool {
        let (mut rx, mut ry) = (self.find(x), self.find(y));
        if rx == ry {
            return false; // already connected (cycle!)
        }
        if self.size[rx] < self.size[ry] {
            std::mem::swap(&mut rx, &mut ry);
        }
        self.parent[ry] = rx;
        self.size[rx] += self.size[ry];
        self.components -= 1;
        true
    }
}
```

### 13. Dynamic Programming (1-D & 2-D)
```rust
// 1-D DP (Space-Optimized Rolling Variables)
pub fn dp_1d_template(nums: &[i32]) -> i32 {
    let (mut prev2, mut prev1) = (0, 0);
    for &x in nums {
        let curr = prev1.max(prev2 + x);
        (prev2, prev1) = (prev1, curr);
    }
    prev1
}

// 2-D DP (Dual Sequence / Grid)
pub fn dp_2d_lcs(text1: &str, text2: &str) -> i32 {
    let (a, b) = (text1.as_bytes(), text2.as_bytes());
    let (m, n) = (a.len(), b.len());
    let mut dp = vec![vec![0; n + 1]; m + 1];
    for i in (0..m).rev() {
        for j in (0..n).rev() {
            dp[i][j] = if a[i] == b[j] {
                1 + dp[i + 1][j + 1]
            } else {
                dp[i + 1][j].max(dp[i][j + 1])
            };
        }
    }
    dp[0][0]
}
```

### 14. Intervals (Sort by Start, Sweep & Merge)
```rust
pub fn merge_intervals(mut intervals: Vec<Vec<i32>>) -> Vec<Vec<i32>> {
    intervals.sort_unstable_by_key(|iv| iv[0]);
    let mut merged: Vec<Vec<i32>> = Vec::new();
    for iv in intervals {
        match merged.last_mut() {
            Some(last) if iv[0] <= last[1] => last[1] = last[1].max(iv[1]),
            _ => merged.push(iv),
        }
    }
    merged
}
```

### 15. Bit Manipulation Essentials
```rust
// Count set bits (Brian Kernighan's trick: clears lowest set bit)
pub fn count_bits(mut n: u32) -> u32 {
    let mut res = 0;
    while n != 0 {
        n &= n - 1;
        res += 1;
    }
    res // (or just n.count_ones())
}

// XOR all elements to find single/missing number
pub fn missing_number_xor(nums: &[i32]) -> i32 {
    let mut res = nums.len() as i32;
    for (i, &x) in nums.iter().enumerate() {
        res ^= i as i32 ^ x;
    }
    res
}
```

---

## Part 3: Complete Blind 75 Problem List & Rust Hints

### 1. Arrays & Hashing (8 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 1 | 1 | **Two Sum** | Easy | `HashMap<i32, i32>` of value → index; `if let Some(&j) = seen.get(&(target - x))` before inserting `x`. | O(n) / O(n) |
| [ ] | 2 | 217 | **Contains Duplicate** | Easy | `HashSet::insert` returns `false` for a repeat: `!nums.into_iter().all(\|x\| seen.insert(x))`. | O(n) / O(n) |
| [ ] | 3 | 242 | **Valid Anagram** | Easy | One `[i32; 26]`: `+1` for each byte of `s`, `-1` for `t` (zip the two `bytes()`), then check all zero. | O(n) / O(1) |
| [ ] | 4 | 49 | **Group Anagrams** | Medium | Arrays are `Hash + Eq`: key a `HashMap<[u8; 26], Vec<String>>` by letter counts; `entry(count).or_default().push(s)` moves `s`. | O(n·k) / O(n·k) |
| [ ] | 5 | 347 | **Top K Frequent Elements** | Medium | Count with `entry`, bucket by frequency in `vec![Vec::new(); n + 1]`, then `into_iter().rev().flatten().take(k)`. | O(n) / O(n) |
| [ ] | 6 | 238 | **Product of Array Except Self** | Medium | `res = vec![1; n]`; prefix pass left→right, suffix pass with `(0..n).rev()`. | O(n) / O(1) |
| [ ] | 7 | 271 | **Encode and Decode Strings** *(Premium)* | Medium | Encode `format!("{}#{}", s.len(), s)`; decode with `split_once('#')`, parse the length, slice `tail[..len]`. | O(n) / O(1) |
| [ ] | 8 | 128 | **Longest Consecutive Sequence** | Medium | Collect into a `HashSet`; only count upward from `x` when `!set.contains(&(x - 1))`. | O(n) / O(n) |

### 2. Two Pointers (3 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 9 | 125 | **Valid Palindrome** | Easy | Work on `as_bytes()`; skip with `is_ascii_alphanumeric()`, compare with `eq_ignore_ascii_case()`. Bonus: `next()` + `next_back()` on one filtered iterator. | O(n) / O(1) |
| [ ] | 10 | 15 | **3Sum** | Medium | `sort_unstable()`, anchor `i in 0..n.saturating_sub(2)`, two pointers; `match sum.cmp(&0)` reads cleaner than if/else chains. | O(n²) / O(1) |
| [ ] | 11 | 11 | **Container With Most Water** | Medium | `l = 0, r = n - 1` as `usize`; area `h[l].min(h[r]) * (r - l) as i32`; move the shorter side. | O(n) / O(1) |

### 3. Sliding Window (4 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 12 | 121 | **Best Time to Buy and Sell Stock** | Easy | Start `min_price = i32::MAX`; each day `min_price = min_price.min(p)`, `best = best.max(p - min_price)`. | O(n) / O(1) |
| [ ] | 13 | 3 | **Longest Substring Without Repeating Characters** | Medium | `[usize; 128]` counts over `as_bytes()`; while the new byte's count `> 1`, shrink `left`. | O(n) / O(1) |
| [ ] | 14 | 424 | **Longest Repeating Character Replacement** | Medium | `[usize; 26]` counts + `max_freq`; shrink while `(right - left + 1) - max_freq > k` (all `usize`, never negative). | O(n) / O(1) |
| [ ] | 15 | 76 | **Minimum Window Substring** | Hard | `need: [i32; 128]` may go negative (extras); track `missing: usize`; `best_len = usize::MAX` means "none". | O(n + m) / O(1) |

### 4. Stack (1 Problem)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 16 | 20 | **Valid Parentheses** | Easy | Push the *expected closer* on each opener; on a closer, `if stack.pop() != Some(ch)` covers both "empty" and "mismatch". | O(n) / O(n) |

### 5. Binary Search (2 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 17 | 153 | **Find Minimum in Rotated Sorted Array** | Medium | `while left < right`: `nums[mid] > nums[right]` → `left = mid + 1`, else `right = mid` — `right` never needs `mid - 1`, so no `usize` underflow. | O(log n) / O(1) |
| [ ] | 18 | 33 | **Search in Rotated Sorted Array** | Medium | Half-open `[left, right)`; one half is sorted — check `target` against it (`nums[right - 1]` is the right end). | O(log n) / O(1) |

### 6. Linked List (6 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 19 | 206 | **Reverse Linked List** | Easy | `while let Some(mut node) = head { head = node.next.take(); node.next = prev; prev = Some(node); }` | O(n) / O(1) |
| [ ] | 20 | 21 | **Merge Two Sorted Lists** | Easy | Stack `dummy` + `tail: &mut ListNode`; pick `src = &mut list1/list2`, `take()` its head, `tail = tail.next.insert(node).as_mut()`. | O(n + m) / O(1) |
| [ ] | 21 | 143 | **Reorder List** | Medium | Count length (no `&mut` slow/fast), walk `&mut` to cut after `ceil(n/2)`, reverse the tail, then weave with `take()`. | O(n) / O(1) |
| [ ] | 22 | 19 | **Remove Nth Node From End of List** | Medium | Two live pointers (one `&mut`) won't borrow-check: count length, walk `len - n` from a boxed dummy, `prev.next = target.next`. | O(n) / O(1) |
| [ ] | 23 | 141 | **Linked List Cycle** | Easy | No Rust on LeetCode (a `Box` list can't cycle). Practice with `Rc<RefCell<Node>>`; compare nodes with `Rc::ptr_eq`, not values. | O(n) / O(1) |
| [ ] | 24 | 23 | **Merge K Sorted Lists** | Hard | Heap of `Reverse((head_val, list_idx))` — plain data, no `Ord` impl for `ListNode`; pop, `take()` from `lists[i]`, push its next. | O(N log k) / O(k) |

### 7. Trees (11 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 25 | 226 | **Invert Binary Tree** | Easy | `let mut n = node.borrow_mut()`; `take()` both children, assign the recursive results swapped; return the same `root`. | O(n) / O(h) |
| [ ] | 26 | 104 | **Maximum Depth of Binary Tree** | Easy | Recurse on a `&Option<Rc<..>>` helper so you don't `clone()` an `Rc` per node; `1 + depth(&n.left).max(depth(&n.right))`. | O(n) / O(h) |
| [ ] | 27 | 100 | **Same Tree** | Easy | `match (p, q)`: `(None, None) => true`, `(Some(a), Some(b)) =>` compare `borrow()`ed vals + recurse, `_ => false`. | O(n) / O(h) |
| [ ] | 28 | 572 | **Subtree of Another Tree** | Easy | Nested `fn same` + `fn walk(node, sub)`: `same(node, sub) \|\| walk(left) \|\| walk(right)`. | O(n·m) / O(h) |
| [ ] | 29 | 235 | **Lowest Common Ancestor of a BST** | Medium | Read `p`/`q` values once; iterate `curr = node.borrow().left.clone()` (cheap `Rc` clone) until the values split. | O(h) / O(1) |
| [ ] | 30 | 102 | **Binary Tree Level Order Traversal** | Medium | `VecDeque` from `root.into_iter()`; per level loop `for _ in 0..q.len()`; `q.extend(n.left.take())` adds a child only if present. | O(n) / O(n) |
| [ ] | 31 | 98 | **Validate Binary Search Tree** | Medium | Pass `(low, high)` as `i64` — node values cover all of `i32`, so `i32::MIN/MAX` can't be "no bound". | O(n) / O(h) |
| [ ] | 32 | 230 | **Kth Smallest Element in a BST** | Medium | Iterative inorder: `while let Some(node) = curr { curr = node.borrow().left.clone(); stack.push(node); }`, pop, count down `k`. | O(h + k) / O(h) |
| [ ] | 33 | 105 | **Construct Binary Tree from Preorder and Inorder** | Medium | `HashMap` value → inorder index; recursive `build(lo, hi, next: &mut usize)` over half-open inorder ranges, left subtree first. | O(n) / O(n) |
| [ ] | 34 | 124 | **Binary Tree Maximum Path Sum** | Hard | `fn gain(node, best: &mut i32) -> i32` replaces Python's `nonlocal`; `let Some(n) = node else { return 0 };`. | O(n) / O(h) |
| [ ] | 35 | 297 | **Serialize and Deserialize Binary Tree** | Hard | Preorder with `"N,"` markers using `write!(out, ...)`; deserialize from `data.split(',')` via `fn build(tokens: &mut impl Iterator<Item = &str>)`. | O(n) / O(n) |

### 8. Tries (3 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 36 | 208 | **Implement Trie (Prefix Tree)** | Medium | `#[derive(Default)]` node with `[Option<Box<TrieNode>>; 26]`; insert with `get_or_insert_with(Default::default)`; walk with `as_deref()?`. | O(L) / O(N·L) |
| [ ] | 37 | 211 | **Design Add and Search Words Data Structure** | Medium | Recursive `dfs(node, word: &[u8])` with `match word.split_first()`; on `b'.'`, `children.iter().flatten().any(...)`. | O(L) / O(N·L) |
| [ ] | 38 | 212 | **Word Search II** | Hard | Store `word: Option<String>` at end nodes and `take()` it when found; DFS gets `&mut` parent so it can prune `children[i] = None`. | O(M·N·4^L) / O(W·L) |

### 9. Heap / Priority Queue (1 Problem)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 39 | 295 | **Find Median from Data Stream** | Hard | `small: BinaryHeap<i32>`, `large: BinaryHeap<Reverse<i32>>`; push into small, move its top to large, rebalance so `small` holds the extra. | O(log n) add, O(1) find |

### 10. Backtracking (2 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 40 | 39 | **Combination Sum** | Medium | Nested `fn dfs(cands, start, remain, path: &mut Vec<i32>, res: &mut Vec<Vec<i32>>)`; sort first so you can `break` once a candidate exceeds `remain`. | O(2^T) / O(T) |
| [ ] | 41 | 79 | **Word Search** | Medium | Pass `&mut [Vec<char>]`; mark `'#'`, recurse with `(r > 0 && dfs(r - 1, ..)) \|\| ...` (short-circuit guards `usize`), restore. | O(M·N·4^L) / O(L) |

### 11. Graphs (6 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 42 | 200 | **Number of Islands** | Medium | You own `grid`: sink land to `'0'` instead of a visited set; BFS neighbours via `checked_add_signed`. | O(M·N) / O(M·N) |
| [ ] | 43 | 133 | **Clone Graph** | Medium | No Rust on LeetCode. Practice with `Rc<RefCell<GraphNode>>`: `HashMap` val → copy, insert the copy *before* recursing into neighbours. | O(V + E) / O(V) |
| [ ] | 44 | 417 | **Pacific Atlantic Water Flow** | Medium | Two `Vec<Vec<bool>>` reach grids; DFS uphill from each ocean's edges; `r.wrapping_sub(1)` fails the `< rows` check at the top edge. | O(M·N) / O(M·N) |
| [ ] | 45 | 207 | **Course Schedule** | Medium | `adj = vec![Vec::new(); n]`, `indegree` vector, Kahn's BFS with `VecDeque`; finished iff `taken == n`. | O(V + E) / O(V + E) |
| [ ] | 46 | 323 | **Number of Connected Components in an Undirected Graph** *(Premium)* | Medium | DSU struct with `components: usize`; `union` returns `bool` and decrements on each real merge. | O(V + E·α(V)) / O(V) |
| [ ] | 47 | 261 | **Graph Valid Tree** *(Premium)* | Medium | `edges.len() == n - 1` and `edges.iter().all(\|e\| uf.union(..))` — any failed union is a cycle. | O(V + E·α(V)) / O(V) |

### 12. Advanced Graphs (1 Problem)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 48 | 269 | **Alien Dictionary** *(Premium)* | Hard | Fixed `[[bool; 26]; 26]` edges + `[i32; 26]` indegree; `words.windows(2)`, first differing byte via `zip().find()`; reject a longer word before its prefix. | O(C) / O(1) |

### 13. 1-D Dynamic Programming (10 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 49 | 70 | **Climbing Stairs** | Easy | Fibonacci with destructuring assignment: `(prev2, prev1) = (prev1, prev1 + prev2)`. | O(n) / O(1) |
| [ ] | 50 | 198 | **House Robber** | Medium | `(prev2, prev1) = (prev1, prev1.max(prev2 + x))` per house. | O(n) / O(1) |
| [ ] | 51 | 213 | **House Robber II** | Medium | Linear helper takes `&[i32]`; answer `rob_linear(&nums[..n - 1]).max(rob_linear(&nums[1..]))` — slices don't copy. | O(n) / O(1) |
| [ ] | 52 | 5 | **Longest Palindromic Substring** | Medium | Expand a half-open window `[l, r)` while `l > 0 && b[l - 1] == b[r]` — avoids `usize` underflow; return `s[l..r].to_string()`. | O(n²) / O(1) |
| [ ] | 53 | 647 | **Palindromic Substrings** | Medium | Same centers, counting each expansion; `break` when `l == 0` before decrementing. | O(n²) / O(1) |
| [ ] | 54 | 91 | **Decode Ways** | Medium | Right-to-left with two rolling vars; two-digit check on bytes: `(10..=26).contains(&((b[i] - b'0') * 10 + (b[i+1] - b'0')))`. | O(n) / O(1) |
| [ ] | 55 | 322 | **Coin Change** | Medium | `dp = vec![amount + 1; amount + 1]` as `usize`; `dp[a] = dp[a].min(1 + dp[a - coin])` when `coin <= a`. | O(A·C) / O(A) |
| [ ] | 56 | 152 | **Maximum Product Subarray** | Medium | Track `cur_max`/`cur_min`; compute both products *before* overwriting either. | O(n) / O(1) |
| [ ] | 57 | 139 | **Word Break** | Medium | `dp[i] = word_dict.iter().any(\|w\| s[i..].starts_with(w.as_str()) && dp[i + w.len()])`. | O(n·m·k) / O(n) |
| [ ] | 58 | 300 | **Longest Increasing Subsequence** | Medium | `tails.partition_point(\|&t\| t < x)` is Python's `bisect_left`; push or overwrite. | O(n log n) / O(n) |

### 14. 2-D Dynamic Programming (2 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 59 | 62 | **Unique Paths** | Medium | One row `vec![1; n]`; for each extra row, `for c in (0..n - 1).rev() { row[c] += row[c + 1]; }`. | O(m·n) / O(n) |
| [ ] | 60 | 1143 | **Longest Common Subsequence** | Medium | `vec![vec![0; n + 1]; m + 1]` over `as_bytes()`; fill from the bottom-right with `.rev()` ranges. | O(m·n) / O(m·n) |

### 15. Greedy (2 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 61 | 53 | **Maximum Subarray** | Medium | Kadane: reset `curr_sum = 0` when negative, then add; seed `max_sum = nums[0]` for all-negative input. | O(n) / O(1) |
| [ ] | 62 | 55 | **Jump Game** | Medium | `goal = n - 1`; for `i in (0..n - 1).rev()`, `if i + nums[i] as usize >= goal { goal = i }`. | O(n) / O(1) |

### 16. Intervals (5 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 63 | 57 | **Insert Interval** | Medium | `into_iter().peekable()` + `next_if(\|iv\| ...)`: copy the ones before, absorb overlaps, then `res.extend(it)`. | O(n) / O(n) |
| [ ] | 64 | 56 | **Merge Intervals** | Medium | `sort_unstable_by_key(\|iv\| iv[0])`; `match merged.last_mut() { Some(last) if iv[0] <= last[1] => ..., _ => push }`. | O(n log n) / O(n) |
| [ ] | 65 | 435 | **Non-overlapping Intervals** | Medium | Sort by start; on overlap count it and keep `prev_end = prev_end.min(iv[1])`. | O(n log n) / O(1) |
| [ ] | 66 | 252 | **Meeting Rooms** *(Premium)* | Easy | Sort, then `intervals.windows(2).all(\|w\| w[1][0] >= w[0][1])`. | O(n log n) / O(1) |
| [ ] | 67 | 253 | **Meeting Rooms II** *(Premium)* | Medium | Sort `starts` and `ends` separately; per start, release rooms while `ends[e] <= s`, then take one; track the max. | O(n log n) / O(n) |

### 17. Math & Geometry (3 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 68 | 48 | **Rotate Image** | Medium | Transpose needs two `&mut` rows: `let (upper, lower) = matrix.split_at_mut(i + 1)` + `mem::swap`; then `row.reverse()`. | O(n²) / O(1) |
| [ ] | 69 | 54 | **Spiral Matrix** | Medium | Half-open bounds `top..bottom`, `left..right`; `extend_from_slice` for the top row, `.iter().rev()` for the bottom row. | O(m·n) / O(1) |
| [ ] | 70 | 73 | **Set Matrix Zeroes** | Medium | `row0_zero = matrix[0].contains(&0)`; mark in row 0 / col 0, apply right-to-left, finish with `matrix[0].fill(0)`. | O(m·n) / O(1) |

### 18. Bit Manipulation (5 Problems)
| Done | # | LC # | Problem | Difficulty | Rust Hint | Time / Space |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: |
| [ ] | 71 | 191 | **Number of 1 Bits** | Easy | Cast to `u32` first, then `n &= n - 1` until zero. Idiomatic Rust: `n.count_ones()`. | O(1) / O(1) |
| [ ] | 72 | 338 | **Counting Bits** | Easy | `dp[i] = dp[i >> 1] + (i & 1) as i32` with `usize` indices. | O(n) / O(n) |
| [ ] | 73 | 190 | **Reverse Bits** | Easy | For `i in 0..32`: `res \|= ((x >> i) & 1) << (31 - i)` on `u32`. Idiomatic Rust: `x.reverse_bits()`. | O(1) / O(1) |
| [ ] | 74 | 268 | **Missing Number** | Easy | Start `res = n as i32`, then `res ^= i as i32 ^ x` for each index/value pair. | O(n) / O(1) |
| [ ] | 75 | 371 | **Sum of Two Integers** | Medium | `i32` is fixed-width two's complement — no `0xFFFFFFFF` mask as in Python: loop `carry = (a & b) << 1; a ^= b; b = carry`. | O(1) / O(1) |
