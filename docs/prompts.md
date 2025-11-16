# Prompts Used for Benchmarking AI Coding Assistants



This document contains the exact prompts given to ChatGPT and Google Gemini for all three tasks.

Each assistant received the same prompt for fairness.



----------------------------------------
Task 1 — Merge Sort
----------------------------------------

Task: Write a Python function named `merge_sort` that accepts a list of integers and returns a sorted list in ascending order.



Requirements:

- Provide only the function definitions (no top-level code or prints).

- The main function must be called `merge_sort`.

- If you use helper functions, include them.

- The function must return the sorted list.





----------------------------------------
Task 2 — Fix Buggy Code
----------------------------------------

Task: Fix this Python code so it correctly computes the sum of the numbers in the list.



Original code:

nums = [1, 2, 3, 4]

total = 0

for i in range(len(nums)):

   total += i

print(total)



Requirements:

- Return a single function named `sum_list(nums)` that accepts a list and returns the sum as an integer.

- Provide only the function definition.

- No prints, no example usage, no top-level code.





----------------------------------------
Task 3 — Iris Dataset (Mean Petal Width)
----------------------------------------

Task: Provide a Python function that loads the Iris dataset from sklearn.datasets, computes the mean petal width for each species, and returns a pandas DataFrame.



Requirements:

- The function must be named `iris_mean_petal_width()`.

- The function must return a pandas DataFrame with two columns:

   ['species', 'mean_petal_width'].

- The DataFrame must contain one row per species (3 rows total).

- No print statements, no writing to files, no top-level code.

- Provide only the function definition + required imports.



