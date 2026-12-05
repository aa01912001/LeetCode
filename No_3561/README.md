Problem Number: 3561. Resulting String After Adjacent Removals

Difficulty: `Medium`

## Problem Description

You are given a string `s` consisting of lowercase English letters.

You **must** repeatedly perform the following operation while the string `s` has **at least two consecutive** characters:

* Remove the **leftmost** pair of **adjacent** characters in the string that are **consecutive** in the alphabet, in either order (e.g., `'a'` and `'b'`, or `'b'` and `'a'`).
* Shift the remaining characters to the left to fill the gap.

Return the resulting string after no more operations can be performed.

**Note:** Consider the alphabet as circular, thus `'a'` and `'z'` are consecutive.

**Example 1:**
```
Input: s = "abc"

Output: "c"

Explanation:

- Remove "ab" from the string, leaving "c" as the remaining string.
- No further operations are possible. Thus, the resulting string after all possible removals is "c".

```
**Constraints:**

- `1 <= s.length <= 10^5`
- `s` consists only of lowercase English letters.

## Solution Intuition

We can use a stack to process each character in `s` from left to right. When the current character is consecutive in the alphabet with the character at the top of the stack, we pop the stack; otherwise, we push the current character onto the stack. Finally, we join the remaining characters in the stack to form the resulting string.