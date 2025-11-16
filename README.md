# AI Assistant Benchmark: ChatGPT vs Google Gemini



## Overview

This project compares the performance of ChatGPT and Google Gemini across three coding tasks:

1. Merge Sort Implementation

2. Fixing Buggy Python Code

3. Iris Dataset (mean petal width per species)



Each model was given the same prompt, and their outputs were tested using an automated evaluation script.



---



## Project Structure



tasks/  

Contains ChatGPT and Gemini solutions for all three tasks.



analysis/  

Contains evaluate.py (script that runs automated tests).



results/  

Contains results.json (final scores and outputs).



article.md  

Technical article explaining the benchmark.



README.md  

Instructions for running the project.



---



## How to Run the Project



### 1. Activate the virtual environment

python -m venv venv  

venv\Scripts\Activate (For Windows)

source venv/bin/activate (For Linux)

pip install -r requirements.txt  



### 2. Run the evaluator

python analysis/evaluate.py  



### 3. View results

notepad results/results.json  



---



## Author

Lithin V.



