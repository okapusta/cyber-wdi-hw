# wdi-hw

Homework for *Wstęp do informatyki z elementami programowania* (Introduction to Computer
Science with Programming). Full assignment (Polish): [`doc/zadania.pdf`](doc/zadania.pdf).

## Rules

- Solve **at least 4** of the 8 tasks.
- Maximum grade for solving N tasks: **N/2 + 1**.
- Each solution needs: a short description, commented code, and program output for sample data.
- Hand in all solutions, in task order, as **one PDF** on Moodle by **end of February 2027**.

## Tasks

1. **System of linear equations.** Solve N linear equations with N unknowns, read from a
   text file. The first line is N; each following line holds the coefficients and the
   constant term (see [`data/multipliers.txt`](data/multipliers.txt)). Must handle
   **indeterminate** (infinitely many solutions) and **inconsistent** (no solution) systems.
   Hint: numpy.
2. **Armstrong numbers.** Find as many as possible of the 88 N-digit numbers equal to the
   sum of their digits raised to the power N (e.g. 153 = 1³ + 5³ + 3³). Tips: precompute
   the powers in an array, and generate only numbers with non-decreasing digits (188, 189,
   199, 222, …), then check whether the sum of powers has the same digits.
3. **Sieve of Eratosthenes.** Find the primes in a given range. Implement it 3 ways (list,
   dict, numpy array) and compare their running times.
4. **Longest words.** Read text from a file and print the 20 longest words. Give results for
   *Pan Tadeusz*.
5. **Gronsfeld cipher.** A Caesar cipher variant with a numeric key: each letter is shifted
   by the next digit of the key, e.g. key `31206` turns `PROGRAMOWANIE` into `SSQGXDNQWGQJG`.
   Write programs that encrypt and decrypt a text file with a given key.
6. **Plotting a 2×2 system.** Use matplotlib to show the solution of 2 equations with 2
   unknowns. Simple version: both in the form `y = ax + b`. Harder version: `ax + by = c`.
   Hint: `eval` is useful.
7. **Letter-arithmetic puzzles.** Digits are replaced by letters A–J, e.g. `ABC * BD = EFGAH`
   → `623 * 29 = 18067`. Read the puzzle from the keyboard as
   `<number> <operator> <number> = <number>` (operators `+ - * /`) and print the solution.
   Some puzzles have more than one solution.
8. **Sudoku generator.** Generate puzzles that have exactly one solution and as many empty
   cells as possible.
