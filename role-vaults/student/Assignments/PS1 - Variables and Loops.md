---
type: assignment
course: "CS 101"
status: in-progress
due: 2026-09-12
---

# PS1 - Variables and Loops

**Course:** [[CS 101 - Introduction to Programming]]
**Due:** 2026-09-12
**Status:** in-progress

## Tasks

- [x] Problem 1: accept two integers and print their sum, difference, and product
- [ ] Problem 2: use a `for` loop to print the first 10 multiples of a given number
- [ ] Problem 3: write a countdown loop from 20 to 1, then print "Liftoff!"

## Working notes

Problem 1 done. Remember `input()` returns a string - cast to `int` before arithmetic.

Problem 2 pattern:

```python
n = int(input("Enter a number: "))
for i in range(1, 11):
    print(n * i)
```

Still need to figure out the cleanest way to structure Problem 3. Could use `range(20, 0, -1)` or a `while` loop with a decrement.

## Resources

- [[Chapter 3 - Control Flow]] - loops and range
- Course portal > Week 2 slides (PDF)
