# LeetCode Solutions

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Testing](https://img.shields.io/badge/Tests-unittest-2ea44f)
![AI-assisted](https://img.shields.io/badge/Contributions-AI--assisted-5b5bd6)

A topic-organized collection of Python interview-practice examples, with
approach notes, complexity analysis, and reproducible tests. Learn the
underlying patterns and revisit difficult edge cases.

The examples are AI-assisted educational contributions, not a claim that
the repository owner personally solved or submitted them. Personal study notes live in
[logs/study.md](logs/study.md). Automated verification runs are separate
in [logs/verification.md](logs/verification.md).

## Progress tracker

Number of distinct example solutions in this repository (not account solves).

<!-- PROGRESS:START -->
| Topic | Easy | Medium | Hard | Total |
| :-- | --: | --: | --: | --: |
| Arrays | 1 | 1 | 0 | 2 |
| Sliding Window | 0 | 1 | 0 | 1 |
| Intervals | 0 | 1 | 0 | 1 |
| Dynamic Programming | 0 | 2 | 0 | 2 |
| Two Pointers | 0 | 0 | 1 | 1 |
| Graphs | 0 | 1 | 0 | 1 |
| Trees | 1 | 0 | 0 | 1 |
| Binary Search | 1 | 0 | 0 | 1 |
| Backtracking | 0 | 1 | 0 | 1 |
| Linked Lists | 1 | 0 | 0 | 1 |
| Heaps | 1 | 0 | 0 | 1 |
| Stacks | 1 | 0 | 0 | 1 |
| **Total** | 6 | 7 | 1 | **14** |
<!-- PROGRESS:END -->

## Start here

| # | Problem | Difficulty | Pattern |
| --: | :-- | :-- | :-- |
| 1 | [Two Sum](solutions/arrays/p0001_two_sum.py) | Easy | Hash map |
| 3 | [Longest Substring Without Repeating Characters](solutions/sliding_window/p0003_longest_substring.py) | Medium | Sliding window |
| 20 | [Valid Parentheses](solutions/stacks/p0020_valid_parentheses.py) | Easy | Stack |
| 42 | [Trapping Rain Water](solutions/two_pointers/p0042_trapping_rain_water.py) | Hard | Two pointers |
| [49](https://leetcode.com/problems/group-anagrams/) | [Group Anagrams](solutions/arrays/p0049_group_anagrams.py) | Medium | Character counts and hash map |
| 56 | [Merge Intervals](solutions/intervals/p0056_merge_intervals.py) | Medium | Sort and scan |
| [78](https://leetcode.com/problems/subsets/) | [Subsets](solutions/backtracking/p0078_subsets.py) | Medium | Backtracking |
| [104](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | [Maximum Depth of Binary Tree](solutions/trees/p0104_maximum_depth_of_binary_tree.py) | Easy | Iterative depth-first search |
| [198](https://leetcode.com/problems/house-robber/) | [House Robber](solutions/dynamic_programming/p0198_house_robber.py) | Medium | Rolling dynamic programming |
| [200](https://leetcode.com/problems/number-of-islands/) | [Number of Islands](solutions/graphs/p0200_number_of_islands.py) | Medium | Breadth-first graph traversal |
| [206](https://leetcode.com/problems/reverse-linked-list/) | [Reverse Linked List](solutions/linked_lists/p0206_reverse_linked_list.py) | Easy | Iterative pointer reversal |
| 322 | [Coin Change](solutions/dynamic_programming/p0322_coin_change.py) | Medium | Bottom-up DP |
| [703](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | [Kth Largest Element in a Stream](solutions/heaps/p0703_kth_largest_element_in_a_stream.py) | Easy | Bounded min-heap |
| [704](https://leetcode.com/problems/binary-search/) | [Binary Search](solutions/binary_search/p0704_binary_search.py) | Easy | Halve the search range |

## Development

Requires Python 3.12 (no third-party Python packages).

```bash
python -m unittest discover -s tests -v
python daily_updater.py
```

The updater reruns the tests and only records successful verification. It
discovers solution metadata and updates the table between the progress
markers. It keeps one record per day in Mumbai time, and rerunning against
the same snapshot on that day makes no change.

## Adding a solution

1. Pick the topic and name it e.g. `p0200_number_of_islands.py`.
2. Start the module docstring with `200. Number of Islands — Medium`
   and include your approach and complexity.
3. Add unit tests, run them, and record your genuine learning in the study log.
4. Commit your own changes. AI-assisted additions are labelled separately.

## Daily practice collection

Sam adds an original solution to an existing LeetCode problem, with
complexity analysis and local tests. Each AI-assisted contribution is
explicitly labelled. No LeetCode submissions are made, and test success
is not a claim of LeetCode acceptance. The automated updater is optional
for refreshing local inventory and verification records.
