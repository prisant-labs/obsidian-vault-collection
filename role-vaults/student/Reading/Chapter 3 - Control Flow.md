---
type: reading
course: "CS 101"
title: "Chapter 3: Control Flow"
source: "Introduction to Python, 2nd ed."
---

## Chapter 3 - Control Flow

**Source:** Introduction to Python, 2nd ed. (Westbrook and Diaz, Riverdale Press, 2025)
**Assigned for:** [[CS 101 - Introduction to Programming]]
**Pages:** 47-82

## Key concepts

### if / elif / else

Conditional branches let the program choose a path based on a Boolean test. Python uses indentation to define blocks - no braces. An `elif` chain is cleaner than deeply nested `if` statements.

### for loops

`for x in iterable:` steps through each item in order. `range(n)` produces integers from 0 to n-1. `range(start, stop, step)` gives more control.

### while loops

`while condition:` repeats as long as the condition is True. Always make sure the condition can eventually become False - otherwise the loop runs forever.

### break and continue

- `break` exits the loop immediately and jumps past the loop body
- `continue` skips the rest of the current iteration and moves to the next one

## Summary notes

The chapter frames if/elif/else as a flowchart: draw the decision tree first, then translate each branch into code. This is useful for complex conditions.

The book distinguishes between "definite" loops (for, when you know the count) and "indefinite" loops (while, when you wait for a condition). Choosing the right type makes the intent clearer to a reader.

## Questions to follow up

- What exactly is "short-circuit evaluation" for `and` / `or`? The chapter mentions it in passing but does not explain.
- When does it make sense to use a `while True:` loop with `break` vs a `while condition:` loop?

## Linked assignments

- [[PS1 - Variables and Loops]] - loop practice
